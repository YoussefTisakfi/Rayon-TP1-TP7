import json
from pathlib import Path

import pytest

from src.make_demo import generer
from src.predict import charger_modele, predict
from src.train import split


def test_dataset():
    rows = generer()
    assert len(rows) == len(set(t for t, _ in rows)) == 290
    assert sum(label == "negative" for _, label in rows) == 145
    x, t, _, _ = split()
    assert set(x).isdisjoint(t)


def test_quality():
    assert json.loads(Path("models/metrics.json").read_text())["f1_macro"] > 0.85


def test_cache():
    assert charger_modele() is charger_modele()
    assert predict("la pompe fuit")["label"] == "negative"


def test_empty():
    with pytest.raises(ValueError):
        predict(" ")
