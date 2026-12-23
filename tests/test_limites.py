import pytest
from hypothesis import given, settings
from hypothesis import strategies as st


def detail(r):
    errors = r.json()["detail"]
    assert (
        isinstance(errors, list)
        and errors
        and all({"loc", "msg", "type"} <= e.keys() for e in errors)
    )


@pytest.mark.parametrize(
    "body,status",
    [
        ({"text": t}, s)
        for t, s in [
            ("", 422),
            ("  ", 422),
            ("a", 200),
            ("a" * 2000, 200),
            ("a" * 2001, 422),
            (42, 422),
            ("\x1f", 422),
        ]
    ]
    + [({}, 422), (None, 422)],
)
def test_limits(client, body, status):
    r = (
        client.post("/predict", json=body)
        if body is not None
        else client.post("/predict", content="{", headers={"Content-Type": "application/json"})
    )
    assert r.status_code == status
    if status == 422:
        detail(r)


@settings(deadline=None)
@given(st.text(min_size=1, max_size=2000).filter(lambda t: bool(t.strip())))
def test_visible(client, t):
    r = client.post("/predict", json={"text": t})
    assert r.status_code == 200
    assert r.json()["label"] in ("POSITIVE", "NEGATIVE", "INDETERMINE")
    assert 0 <= r.json()["score"] <= 1


@settings(deadline=None)
@given(st.text(alphabet=" \t\r\n\u2003\u00a0\x1f", min_size=1, max_size=2000))
def test_blank(client, t):
    r = client.post("/predict", json={"text": t})
    assert r.status_code == 422
    detail(r)
