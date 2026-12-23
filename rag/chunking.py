import os
import re

MOTS_MAX = 150


def chunks(raw, size=MOTS_MAX):
    if size <= 20:
        raise ValueError("Taille supérieure à 20 attendue")
    if os.getenv("RAG_NETTOYER", "1") != "0":
        raw = re.sub(r"<!--.*?(?:-->|$)", "", raw, flags=re.S)
    title = "Introduction"
    for part in re.split(r"(?m)^(#{1,6} [^\n]+)$", raw):
        if part.startswith("#"):
            title = part.lstrip("# ")
            continue
        words = part.split()
        for start in range(0, len(words), size - 20):
            yield title, " ".join(words[start : start + size])
            if start + size >= len(words):
                break
