"""Construit les trois variantes dans une copie temporaire sans données ni secrets."""

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from time import perf_counter


def measure(folder, version):
    tag = "rayon-mesure:" + version
    result = {}
    for phase in ("initial", "apres_commentaire"):
        if phase == "apres_commentaire":
            with (folder / "api/main.py").open("a", encoding="utf8") as f:
                f.write("\n# Test du cache " + version + "\n")
        start = perf_counter()
        proc = subprocess.run(
            ["docker", "build", "--progress=plain", "-t", tag, "."],
            cwd=folder,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf8",
            errors="replace",
        )
        elapsed = round(perf_counter() - start, 2)
        print(proc.stdout[-3000:], flush=True)
        proc.check_returncode()
        contexts = re.findall(r"transferring context: ([0-9.]+[kMGT]?B)", proc.stdout)
        step = re.search(r"(?m)^(#\d+) .*RUN pip install", proc.stdout)
        result[phase] = {
            "secondes": elapsed,
            "contexte": contexts[-1] if contexts else None,
            "pip_cache": step[1] + " CACHED" in proc.stdout if step else None,
        }
        print(version, phase, result[phase], flush=True)
    result["octets"] = int(
        subprocess.check_output(["docker", "image", "inspect", tag, "--format", "{{.Size}}"])
    )
    return result


if __name__ == "__main__":
    values = {}
    output = Path("docs/mesures/docker.json")
    output.parent.mkdir(exist_ok=True, parents=True)
    for version in ["v1", "v2", "v3"]:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for item in ["api", "llm", "sentiment_app", "rag"]:
                shutil.copytree(
                    item, folder / item, ignore=shutil.ignore_patterns("__pycache__", ".env")
                )
            for file in ["requirements-api.txt", ".dockerignore"]:
                shutil.copy(file, folder)
            shutil.copy(
                "Dockerfile" if version == "v3" else "etapes/Dockerfile." + version,
                folder / "Dockerfile",
            )
            values[version] = measure(folder, version)
            output.write_text(json.dumps(values, indent=2), encoding="utf8")
