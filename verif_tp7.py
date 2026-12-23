import os
import sys
from pathlib import Path

import httpx

from rag.engine import db, encoder


def model():
    root = os.getenv("LLM_BASE_URL", "http://localhost:11434/v1")
    r = httpx.get(root + "/models", timeout=6)
    r.raise_for_status()
    return any(x["id"] == os.getenv("LLM_MODEL", "qwen2.5:3b") for x in r.json()["data"])


checks = {
    "Python": lambda: sys.version_info.major == 3 and sys.version_info.minor >= 11,
    "Corpus": lambda: len(list(Path("data/corpus").glob("*.md"))) >= 7,
    "Questions": lambda: Path("data/eval_rag.jsonl").exists(),
    "Ollama": model,
    "Vecteurs": lambda: len(encoder().encode("essai")) > 0,
    "Chroma": lambda: db().heartbeat() > 0,
    "Seuil": lambda: 0 <= float(os.getenv("RAG_SEUIL", ".65")) <= 1,
}
total = 0
for name, test in checks.items():
    try:
        ok = test()
        total += int(ok)
        print(name, "OK" if ok else "à vérifier")
    except Exception as exc:
        print(name, type(exc).__name__, str(exc)[:160])
print(f"{total}/7")
sys.exit(int(total < 7))
