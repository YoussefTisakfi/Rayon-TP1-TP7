import json
import sys
from pathlib import Path

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

ROOT = Path(__file__).resolve().parents[1]


def split(real=False):
    if real:
        data = pd.read_parquet(
            "https://huggingface.co/datasets/tblard/allocine/resolve/main/allocine/validation-00000-of-00001.parquet"
        )
        data["label"] = data.label.map({1: "positive", 0: "negative"})
    else:
        data = pd.read_csv(ROOT / "data/demo_reviews.csv")
    clean = data.dropna(subset=["review", "label"]).drop_duplicates("review", keep=False)
    return train_test_split(
        clean.review, clean.label, random_state=42, test_size=0.2, stratify=clean.label
    )


def experience(real=False):
    x, t, y, v = split(real)
    if not real:
        # Ces exemples supplémentaires ne changent ni le découpage ni le test.
        extra = pd.read_csv(ROOT / "data/avis_contrastes.csv")
        if not extra.review.is_unique or set(extra.review).intersection(x):
            raise ValueError("Doublon dans les avis d'entraînement")
        if set(extra.review).intersection(t):
            raise ValueError("Un avis de test figure dans les exemples supplémentaires")
        x = pd.concat([x, extra.review], ignore_index=True)
        y = pd.concat([y, extra.label], ignore_index=True)
    model = make_pipeline(
        TfidfVectorizer(ngram_range=(1, 2), strip_accents="unicode", sublinear_tf=True),
        LogisticRegression(C=4, random_state=42, max_iter=800),
    )
    return model.fit(x, y), t, v


if __name__ == "__main__":
    real = "--allocine" in sys.argv
    model, t, v = experience(real)
    scores = classification_report(v, model.predict(t), output_dict=True)
    report = dict(
        source="allocine" if real else "demo",
        n_test=len(t),
        f1_macro=scores["macro avg"]["f1-score"],
        recall_negative=scores["negative"]["recall"],
        accuracy=scores["accuracy"],
    )
    folder = ROOT / "models"
    folder.mkdir(exist_ok=True)
    joblib.dump(model, folder / "sentiment.joblib")
    (folder / "metrics.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    print(report)
    sys.exit(int(report["f1_macro"] < 0.85))
