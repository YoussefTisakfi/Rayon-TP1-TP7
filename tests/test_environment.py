from pathlib import Path

import pytest


@pytest.mark.parametrize(
    "path",
    "README.md .gitignore requirements.txt requirements.lock scripts/setup.ps1 scripts/setup.sh scripts/check_setup.py docs/cadrage data/sample_reviews.csv src/train.py api/main.py ui/app.py .github/workflows/ci.yml .env.example Dockerfile tests models/metrics.json requirements-dev.txt requirements-ui.txt requirements-api.txt requirements-rag.txt pyproject.toml docker-compose.yml".split(),
)
def test_structure(path):
    assert Path(path).exists()
