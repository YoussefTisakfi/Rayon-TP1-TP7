import csv

import pytest

with open("data/jeu_or.csv", encoding="utf8") as f:
    rows = list(csv.DictReader(f))


@pytest.mark.parametrize(
    "row",
    [
        pytest.param(
            r,
            marks=pytest.mark.xfail(strict=True, reason=r["erreur_connue"], raises=AssertionError)
            if r["erreur_connue"]
            else (),
        )
        for r in rows
    ],
)
def test_gold(client, row):
    r = client.post("/predict", json={"text": row["text"]})
    r.raise_for_status()
    if row.get("decision_requise") == "oui":
        assert r.json()["label"] == row["attendu"]
    else:
        assert r.json()["label"] in (row["attendu"], "INDETERMINE")
