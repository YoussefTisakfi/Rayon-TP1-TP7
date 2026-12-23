"""Comparer la génération lorsque le chapitre est déjà connu du lecteur."""

import json
import os
from pathlib import Path
from time import perf_counter

import httpx

from rag.engine import ask

if __name__ == "__main__":
    os.environ["CHROMA_DIR"] = str(Path("data/chroma/mesures").resolve())
    root = Path("docs/mesures")
    base = json.loads((root / "evaluation.json").read_text(encoding="utf8"))
    os.environ["RAG_SEUIL"] = str(base["seuil"])
    rows = []
    for item in base["questions"]:
        if not item["tp"]:
            continue
        start = perf_counter()
        try:
            result = ask(item["question"], k=1, tp=item["tp"])
        except httpx.HTTPStatusError as exc:
            print(exc.response.text[:400], flush=True)
            result = {"motif": f"Erreur HTTP {exc.response.status_code} du serveur local"}
        elapsed = round(perf_counter() - start, 3)
        rows.append({"tp": item["tp"], "question": item["question"], "total_s": elapsed, **result})
        print(item["tp"], result.get("motif", "citée"), elapsed, flush=True)
        (root / "filtre.json").write_text(
            json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf8"
        )
