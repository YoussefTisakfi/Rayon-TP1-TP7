"""Avis synthétiques de cyclistes. Chaque paire contexte / observation est unique."""

import csv
from pathlib import Path
from random import Random

CONTEXTES = [
    "Après deux sorties",
    "Au retour de la randonnée",
    "Sur mon vélo de ville",
    "Après la pose",
    "Pour mon trajet quotidien",
    "Sous la pluie",
    "Dimanche dernier",
    "Sur la piste",
    "En voyage",
    "Après trois semaines",
]
AVIS = {
    "positive": [
        "le freinage est excellent",
        "la selle reste confortable",
        "le montage est facile",
        "la lumière est puissante",
        "le pneu tient bien",
        "le panier est solide",
        "le casque est parfait",
        "la qualité est excellente",
        "je recommande cet achat",
        "je suis très satisfait",
        "la pompe fonctionne bien",
        "le réglage est précis",
        "la sacoche est étanche",
        "le câble est impeccable",
        "la livraison rapide me plaît",
    ],
    "negative": [
        "le freinage est mauvais",
        "la selle reste inconfortable",
        "le montage est impossible",
        "la lumière est faible",
        "le pneu se dégonfle",
        "le panier est cassé",
        "le casque est défectueux",
        "la qualité est médiocre",
        "je regrette cet achat",
        "je suis très déçu",
        "la pompe fuit",
        "le réglage est instable",
        "la sacoche prend l'eau",
        "le câble est abîmé",
        "la livraison en retard me déçoit",
    ],
}


def generer():
    rng = Random(42)
    rows = []
    for label, phrases in AVIS.items():
        autres = AVIS["negative" if label == "positive" else "positive"]
        pairs = [(c, p) for c in CONTEXTES for p in phrases]
        rng.shuffle(pairs)
        for i, (c, p) in enumerate(pairs[:145]):
            if i < 15:
                p = autres[i] + ", mais au final " + p
            rows.append((f"{c}, {p}.", label))
    rng.shuffle(rows)
    return rows


if __name__ == "__main__":
    with (Path(__file__).resolve().parents[1] / "data/demo_reviews.csv").open(
        "w", encoding="utf8", newline=""
    ) as f:
        csv.writer(f).writerows([("review", "label"), *generer()])
