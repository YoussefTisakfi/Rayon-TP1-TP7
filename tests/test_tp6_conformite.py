from pathlib import Path

import pytest
import yaml

services = yaml.safe_load(Path("docker-compose.yml").read_text())["services"]


@pytest.mark.parametrize(
    "file,token",
    [
        ["Dockerfile", " AS build"],
        ["Dockerfile", "COPY --from="],
        ["Dockerfile", "USER appuser"],
        ["Dockerfile", "HEALTHCHECK"],
        ["Dockerfile", "0.0.0.0"],
        [".dockerignore", ".venv"],
        [".dockerignore", ".env"],
        [".dockerignore", "models/"],
        [".dockerignore", "data/"],
        [".gitignore", ".env"],
        [".gitignore", "*.joblib"],
        ["ui/Dockerfile", "HEALTHCHECK"],
        ["ui/Dockerfile", "USER appuser"],
        ["etapes/Dockerfile.v1", "COPY . ."],
        ["etapes/Dockerfile.v2", "HEALTHCHECK"],
    ],
)
def test_file(file, token):
    assert token in Path(file).read_text()


def test_host():
    assert services["ui"]["environment"]["API_URL"] == "http://api:8000"


def test_ready():
    assert services["ui"]["depends_on"]["api"]["condition"] == "service_healthy"


def test_profile():
    assert services["mlflow"]["profiles"] == ["tracking"]


def test_read_only():
    assert services["api"]["volumes"][0].endswith(":ro")


def test_cache():
    f = Path("Dockerfile").read_text()
    assert f.index("requirements-api") < f.index("pip install") < f.index("COPY api")
