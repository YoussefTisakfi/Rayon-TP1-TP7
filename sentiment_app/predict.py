import os
from functools import lru_cache
from pathlib import Path
from typing import Any, Literal, TypedDict

import joblib


class Verdict(TypedDict):
    label: Literal["negative", "positive"]
    score: float


def chemin_modele() -> Path:
    return Path(
        os.getenv("MODEL_PATH") or os.getenv("SENTIMENT_MODELE") or "models/sentiment.joblib"
    )


@lru_cache(maxsize=1)
def charger_modele() -> Any:
    return joblib.load(chemin_modele())


def predict(text: str) -> Verdict:
    if not text.strip():
        raise ValueError("Avis vide")
    model = charger_modele()
    prob = model.predict_proba([text.strip()])[0]
    i = prob.argmax()
    return {"label": model.classes_[i], "score": float(prob[i])}
