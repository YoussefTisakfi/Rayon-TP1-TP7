import subprocess
import tomllib
from pathlib import Path

import pytest

pytestmark = pytest.mark.skipif(not Path(".git").exists(), reason="Archive sans historique")


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf8").splitlines()


def test_authors():
    config = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf8"))
    mode = config["tool"].get("rayon", {}).get("mode", "binome")
    minimum = {"individuel": 1, "binome": 2}
    assert mode in minimum, f"Mode de participation inconnu : {mode}"
    authors = {email.strip().casefold() for email in git("log", "--format=%aE") if email.strip()}
    assert len(authors) >= minimum[mode], (
        f"Mode {mode} : {minimum[mode]} auteur(s) requis, {len(authors)} trouvé(s)"
    )


def test_secrets():
    assert not git("log", "--format=%H", "--", ".env", ".venv")


def test_history():
    assert not git("log", "--format=%H", "--", "models/*.joblib")
