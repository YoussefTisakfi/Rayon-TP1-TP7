import httpx
import pytest

from ui.client import analyse


@pytest.mark.parametrize("status,msg", [(422, "refusée"), (503, "indisponible"), (500, "erreur")])
def test_errors(monkeypatch, status, msg):
    monkeypatch.setattr(httpx, "request", lambda *a, **k: httpx.Response(status))
    assert msg in analyse("ok")["erreur"]


def test_offline(monkeypatch):
    def down(*a, **k):
        raise httpx.ConnectError("offline")

    monkeypatch.setattr(httpx, "request", down)
    assert "injoignable" in analyse("ok")["erreur"]


@pytest.mark.parametrize("label", ["POSITIVE", "NEGATIVE", "INDETERMINE"])
def test_ok(monkeypatch, label):
    monkeypatch.setattr(
        httpx, "request", lambda *a, **k: httpx.Response(200, json={"score": 0.7, "label": label})
    )
    assert analyse("ok")["verdict"] == label
