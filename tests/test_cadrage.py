import re
from pathlib import Path

import pytest


@pytest.mark.parametrize("n", [1, 2, 3])
@pytest.mark.parametrize("check", ["choix", "raisons", "rubriques", "mesure"])
def test_case(n, check):
    text = next(Path("docs/cadrage").glob(f"cas{n}-*.md")).read_text(encoding="utf8")
    if check == "choix":
        assert text.count("[x]") == 1
    if check == "raisons":
        assert len(set(re.findall(r"\([abcd]\)", text))) >= 2
    if check == "rubriques":
        assert len(text.split("## ")) == 9
    if check == "mesure":
        assert "%" in text
