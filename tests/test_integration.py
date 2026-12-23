from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from api import model
from api.main import app
from sentiment_app.predict import charger_modele


@pytest.fixture
def client():
    with TestClient(app) as current:
        yield current


def test_start():
    with TestClient(app) as c:
        assert c.get("/health").json()["model"]


def test_missing(tmp_path, monkeypatch):
    monkeypatch.setenv("MODEL_PATH", str(tmp_path / "absent"))
    charger_modele.cache_clear()
    with pytest.raises(FileNotFoundError), TestClient(app):
        pass


def test_unloaded(client, monkeypatch):
    monkeypatch.setattr(app.state, "model", None)
    assert client.get("/health").status_code == 503
    assert client.post("/predict", json={"text": "x"}).status_code == 503


@pytest.mark.parametrize("failure", [ValueError, RuntimeError])
def test_fault(client, monkeypatch, failure):
    def crash(text):
        raise failure("bug interne")

    monkeypatch.setattr(app.state, "model", SimpleNamespace(predict=crash))
    r = client.post("/predict", json={"text": "ok"})
    assert r.status_code == 500 and "bug interne" not in r.text


def test_classes(monkeypatch):
    monkeypatch.setattr(model, "charger_modele", lambda: SimpleNamespace(classes_=["autre"]))
    with pytest.raises(ValueError, match="Classes"), TestClient(app):
        pass
