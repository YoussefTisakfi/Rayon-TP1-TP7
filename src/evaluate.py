import sys

import joblib
from sklearn.metrics import confusion_matrix

from train import ROOT, split

if __name__ == "__main__":
    _, t, _, v = split("--allocine" in sys.argv)
    pred = joblib.load(ROOT / "models/sentiment.joblib").predict(t)
    print("Lignes réelles, colonnes prédites (negative, positive)")
    print(confusion_matrix(v, pred, labels=["negative", "positive"]))
    for text, actual, guess in zip(t, v, pred, strict=False):
        if actual != guess:
            print(actual, guess, text)
