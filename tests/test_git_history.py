import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.skipif(not Path(".git").exists(), reason="Archive sans historique")


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf8").splitlines()


def test_authors():
    assert len(set(git("log", "--format=%ae"))) >= 2


def test_secrets():
    assert not git("log", "--format=%H", "--", ".env", ".venv")


def test_history():
    assert not git("log", "--format=%H", "--", "models/*.joblib")
