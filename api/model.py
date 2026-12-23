import os
from typing import TypedDict

from sentiment_app.predict import charger_modele, predict

from .schemas import Label

SEUIL_ABSTENTION = float(os.getenv("SEUIL_ABSTENTION", "0.60"))
MAPPING: dict[str, Label] = {"positive": "POSITIVE", "negative": "NEGATIVE"}


class Resultat(TypedDict):
    label: Label
    score: float


class SentimentClassifier:
    name = "Rayon · TF-IDF / logistique"

    def __init__(self) -> None:
        if set(charger_modele().classes_) != set(MAPPING):
            raise ValueError("Classes incompatibles")

    def predict(self, text: str) -> Resultat:
        result = predict(text)
        label: Label = (
            "INDETERMINE" if result["score"] < SEUIL_ABSTENTION else MAPPING[result["label"]]
        )
        return {"label": label, "score": result["score"]}
