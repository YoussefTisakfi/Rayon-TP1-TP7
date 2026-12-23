import json
from pathlib import Path

import pytest

from rag import engine
from rag.chunking import chunks


@pytest.mark.parametrize(
    "raw",
    [
        '{"choix":0}',
        '{"choix":2}',
        '{"choix":true}',
        '{"choix":-1}',
        '{"choix":1,"extrait":"invention"}',
    ],
)
def test_invalid_selection(monkeypatch, raw):
    monkeypatch.setattr(engine, "chat", lambda *args: (raw, {}, 0))
    result = engine.generate(
        "Quel seuil ?", [{"source": "x", "texte": "Le seuil est fixé à 0,65."}]
    )
    assert result["abstention"] and not result["citations"]


def test_select_original(monkeypatch):
    monkeypatch.setattr(engine, "chat", lambda *args: ('{"choix":1}', {}, 0))
    text = "Le seuil est fixé à 0,65."
    result = engine.generate("Quel seuil ?", [{"source": "fiche.md@1", "texte": "Note — " + text}])
    assert result["citations"] == [{"source": "fiche.md@1", "extrait": text}]
    assert result["reponse"] == text


def test_saved_citations():
    sources = {}
    for file in Path("data/corpus").glob("TP*.md"):
        for i, (title, body) in enumerate(chunks(file.read_text(encoding="utf8"))):
            sources[f"{file.name}@{i}"] = title + " — " + body
    report = json.loads(Path("docs/mesures/evaluation.json").read_text(encoding="utf8"))
    assert len(report["questions"]) == 14
    for item in report["questions"]:
        if item["tp"] is None:
            assert item["abstention"] and not item["citations"]
            continue
        assert not item["abstention"] and item["citations"]
        for cite in item["citations"]:
            assert cite["source"].startswith(item["tp"] + "_")
            assert cite["extrait"] in sources[cite["source"]]
            assert cite["extrait"] == item["reponse"]
