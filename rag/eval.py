import json
import sys
from pathlib import Path

from .engine import ask, search

if __name__ == "__main__":
    good = 0
    inside = []
    outside = []
    for line in Path("data/eval_rag.jsonl").read_text(encoding="utf8").splitlines():
        item = json.loads(line)
        q, target = item["question"], item["tp"]
        hits = search(q)
        if not hits:
            raise SystemExit("Indexer le corpus avant l'évaluation")
        (inside if target else outside).append(hits[0]["score"])
        if target:
            good += int(any(h["source"].startswith(target) for h in hits))
        print(q, hits[0]["source"], hits[0]["score"], flush=True)
        if "--recherche" not in sys.argv:
            print(ask(q), flush=True)
    print(
        {
            "rappel@4": good / len(inside),
            "score_top_min_in": min(inside),
            "score_top_max_out": max(outside),
        }
    )
