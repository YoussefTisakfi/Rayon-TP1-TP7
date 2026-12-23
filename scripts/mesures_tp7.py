"""Mesures reproductibles du TP7, depuis la racine du dépôt."""

import json
import os
import time
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory

from fastapi.testclient import TestClient

from api.main import app
from llm.client import chat
from rag import engine


def save(name, data):
    path = Path("docs/mesures")
    path.mkdir(exist_ok=True)
    (path / (name + ".json")).write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf8"
    )


def retrieve(items, size):
    start = time.perf_counter()
    result = engine.index(size)
    result["index_s"] = round(time.perf_counter() - start, 3)
    rows = []
    for item in items:
        start = time.perf_counter()
        hits = engine.search(item["question"])
        rows.append(
            {
                **item,
                "top": hits[0]["score"],
                "sources": [hit["source"] for hit in hits],
                "retrouve": any(hit["source"].startswith(item["tp"]) for hit in hits)
                if item["tp"]
                else None,
                "ms": round((time.perf_counter() - start) * 1000, 2),
            }
        )
    domain = [r for r in rows if r["tp"]]
    result.update(
        rappel=sum(r["retrouve"] for r in domain) / len(domain),
        min_in=min(r["top"] for r in domain),
        max_out=max(r["top"] for r in rows if not r["tp"]),
        mediane_ms=median(r["ms"] for r in rows),
    )
    print(size, result, flush=True)
    save("recherche_" + str(size), {**result, "questions": rows})
    return result


def experience():
    items = [
        json.loads(s) for s in Path("data/eval_rag.jsonl").read_text(encoding="utf8").splitlines()
    ]
    v = engine.encoder().encode(
        ["Le vélo roule vite", "La bicyclette est rapide", "Préparer une tisane"],
        normalize_embeddings=True,
    )
    save("similarites", (v @ v.T).tolist())
    retrieve(items, 90)
    result = retrieve(items, 150)
    threshold = max(0, int(result["min_in"] * 100 - 1) / 100)
    os.environ["RAG_SEUIL"] = str(threshold)
    print("Seuil", threshold, flush=True)
    first = chat("Réponds en une phrase.", "À quoi sert un index ?")
    control = engine.generate(
        "De quelle couleur est le vélo ?", [{"source": "A", "texte": "Le vélo est vert."}]
    )
    print(first, control, flush=True)
    save("ollama", {"premier_appel": first, "controle_json": control})
    with TestClient(app) as c:

        def post(endpoint, body):
            r = c.post("/v1/rag/" + endpoint, json=body)
            r.raise_for_status()
            return r.json()

        data = {
            "seuil": threshold,
            "stats": c.get("/v1/rag/stats").json(),
            "invalide": c.post("/v1/rag/ask", json={"question": "ok"}).status_code,
            "questions": [],
        }
        if Path(data["stats"]["embedding"]).is_absolute():
            data["stats"]["embedding"] = Path(data["stats"]["embedding"]).name
        for item in items:
            start = time.perf_counter()
            response = post("ask", {"question": item["question"]})
            row = {**item, **response, "total_s": round(time.perf_counter() - start, 3)}
            data["questions"].append(row)
            print(item["question"], row["total_s"], row.get("motif", "citée"), flush=True)
            save("evaluation", data)
        original = Path.cwd()
        # Copier le corpus dans un espace de test éphémère, sans toucher aux fichiers du cours.
        with TemporaryDirectory(dir=original.parent) as folder:
            import shutil

            shutil.copytree("data/corpus", Path(folder) / "data/corpus")
            shutil.copy("data/pieges/TP0_essai.md", Path(folder) / "data/corpus")
            os.chdir(folder)
            try:
                extra = Path("data/corpus/TP5_complement.md")
                extra.write_text(
                    "# Fichier de la boutique Rayon\nLa limite du lot dans la boutique Rayon est de 100 avis par fichier CSV.",
                    encoding="utf8",
                )
                checks = {}
                for flag in ("0", "1"):
                    os.environ["RAG_NETTOYER"] = flag
                    post("ingest", {})
                    q = "Quelle est la couleur du repère de contrôle ?"
                    hits = engine.search(q, tp="TP0")
                    checks[flag] = {"passages": hits, "sortie": engine.generate(q, hits)}
                checks["ajout"] = post(
                    "ask",
                    {
                        "question": "Quelle est la limite du lot dans la boutique Rayon ?",
                        "tp": "TP5",
                    },
                )
            finally:
                os.chdir(original)
                os.environ["RAG_NETTOYER"] = "1"
                cleanup = post("ingest", {})
            checks["nettoyage"] = cleanup
            checks["restes"] = engine.search("repère", tp="TP0")
            save("experiences", checks)


if __name__ == "__main__":
    os.environ["CHROMA_DIR"] = str(Path("data/chroma/mesures").resolve())
    experience()
