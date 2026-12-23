import pytest
from streamlit.testing.v1 import AppTest

import ui.client


@pytest.mark.parametrize(
    "label,kind",
    [
        ("POSITIVE", "success"),
        ("NEGATIVE", "error"),
        ("INDETERMINE", "warning"),
        ("ERREUR", "error"),
    ],
)
def test_page(monkeypatch, label, kind):
    monkeypatch.setattr(ui.client, "call", lambda path: {"model": "test"})
    monkeypatch.setattr(
        ui.client,
        "analyse",
        lambda t: {"verdict": label, "score": 0.6, "erreur": "refus" if label == "ERREUR" else ""},
    )
    page = AppTest.from_file("ui/app.py").run()
    page.text_area[0].input("test")
    page.button[0].click().run()
    assert not page.exception and page.main.get(kind)


def test_rag_page():
    page = AppTest.from_file("ui/rag_app.py").run()
    assert page.text_input and not page.exception
