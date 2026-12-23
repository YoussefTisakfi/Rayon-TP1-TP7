"""Comparer les transferts avec des données factices dans deux répertoires isolés."""

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

if __name__ == "__main__":
    results = {}
    for mode in ("sans_filtre", "avec_filtre"):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "Dockerfile").write_text("FROM scratch\nCOPY . /test/\n", encoding="utf8")
            (folder / ".env").write_text("FICTIF=demonstration", encoding="ascii")
            (folder / "data").mkdir()
            (folder / "data/echantillon").write_bytes(bytes(2 * 1024 * 1024))
            shutil.copy("requirements-api.txt", folder)
            if mode == "avec_filtre":
                shutil.copy(".dockerignore", folder)
            build = subprocess.run(
                [
                    "docker",
                    "build",
                    "--progress=plain",
                    "--no-cache",
                    "--output=type=cacheonly",
                    ".",
                ],
                cwd=folder,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                encoding="utf8",
                errors="replace",
            )
            print(build.stdout)
            build.check_returncode()
            results[mode] = re.findall(r"transferring context: ([0-9.]+[kMGT]?B)", build.stdout)[-1]
    target = Path("docs/mesures/contexte.json")
    target.parent.mkdir(exist_ok=True, parents=True)
    target.write_text(json.dumps(results, indent=2), encoding="utf8")
    print(results)
