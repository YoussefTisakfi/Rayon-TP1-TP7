import pytest


def test_ready(client):
    assert "Rayon" in client.get("/health").json()["model"]


@pytest.mark.parametrize(
    "text,label",
    [
        ("la pompe fuit", "NEGATIVE"),
        ("le panier est solide", "POSITIVE"),
        ("zzxqw", "INDETERMINE"),
        ("je suis très satisfait", "POSITIVE"),
        ("je regrette cet achat", "NEGATIVE"),
    ],
)
def test_label(client, text, label):
    r = client.post("/predict", json={"text": text})
    assert r.status_code == 200 and r.json()["label"] == label
    assert 0 <= r.json()["score"] <= 1


@pytest.mark.parametrize(
    "data", [{}, {"text": 0}, {"text": ""}, {"text": None}, {"text": []}, {"text": True}]
)
def test_invalid(client, data):
    assert client.post("/predict", json=data).status_code == 422
