import json

import pytest

from rag import engine
from rag.chunking import chunks

hits = [{"source": "TP1", "texte": "Le vélo bleu", "score": 0.8}]


def test_short(client):
    assert client.post("/v1/rag/ask", json={"question": "ok"}).status_code == 422


def test_filter(monkeypatch):
    monkeypatch.setenv("RAG_NETTOYER", "1")
    assert list(chunks("a<!-- secret -->b"))[0][1] == "ab"


def test_raw(monkeypatch):
    monkeypatch.setenv("RAG_NETTOYER", "0")
    assert "secret" in list(chunks("a<!-- secret -->b"))[0][1]


def test_title():
    assert list(chunks("# Sujet\ntexte")) == [("Sujet", "texte")]


def test_overlap():
    a, b = list(chunks(" ".join(map(str, range(170)))))
    assert a[1].split()[-20:] == b[1].split()[:20]


def test_size():
    with pytest.raises(ValueError):
        list(chunks("abc", 10))


@pytest.mark.parametrize("values", [[], [{"score": 0.01}]])
def test_gate(monkeypatch, values):
    monkeypatch.setattr(engine, "search", lambda *args: values)
    assert not engine.ask("Pourquoi ?")["llm_appele"]


@pytest.mark.parametrize(
    "source,quote,valid",
    [("TP1", "vélo bleu", True), ("TP2", "vélo bleu", False), ("TP1", "vélo blanc", False)],
)
def test_cite(monkeypatch, source, quote, valid):
    raw = json.dumps(
        {
            "reponse": "bleu",
            "abstention": False,
            "citations": [{"source": source, "extrait": quote}],
        }
    )
    monkeypatch.setattr(engine, "chat", lambda *args: (raw, {}, 0))
    assert engine.generate("couleur ?", hits)["abstention"] != valid


def test_retry(monkeypatch):
    calls = []

    def fake(*args):
        calls.append(1)
        return "invalid", {}, 1

    monkeypatch.setattr(engine, "chat", fake)
    assert engine.generate("couleur ?", hits)["abstention"] and len(calls) == 2


def test_stats(client, monkeypatch):
    monkeypatch.setattr(engine, "stats", lambda: {"chunks": 3})
    assert client.get("/v1/rag/stats").json()["chunks"] == 3


def test_ingest(client, monkeypatch):
    monkeypatch.setattr(engine, "index", lambda: {"chunks": 4})
    assert client.post("/v1/rag/ingest").json()["chunks"] == 4


def test_down(client, monkeypatch):
    def down(*args):
        raise RuntimeError()

    monkeypatch.setattr(engine, "ask", down)
    assert client.post("/v1/rag/ask", json={"question": "Test ?"}).status_code == 503
