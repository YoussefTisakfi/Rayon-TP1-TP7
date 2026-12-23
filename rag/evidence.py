"""Découper les passages en extraits attribuables sans en réécrire le texte."""

import re
import unicodedata


def words(text):
    plain = unicodedata.normalize("NFKD", text.casefold()).encode("ascii", "ignore").decode()
    common = set(
        "quel quels quelle quelles est les des une pour dans sont comment pourquoi sur par avec aux que qui avant faut faire peut plus doit entre avoir".split()
    )
    return {
        w.removesuffix("s")
        for w in re.findall(r"[a-z0-9]+", plain)
        if (len(w) > 2 or w == "f1") and w not in common
    }


def excerpts(question, hits):
    query = words(question)
    options = []
    for rank, hit in enumerate(hits):
        text = hit["texte"]
        title, sep, body = text.partition(" — ")
        if not sep:
            title, body = "", text
        parts = (
            re.split(r"(?<=[.!?])\s+(?=[A-ZÉÀÇ])|\s+(?=\| \||- \[ \]|\d+\. )", body)
            if len(body) > 420
            else [body]
        )
        for part in parts:
            part = part.strip()
            if len(part) < 5:
                continue
            if len(part) > 550:
                pos = max(
                    (m.start() for m in re.finditer(r"\w+", part) if words(m[0]) & query), default=0
                )
                start = max(0, min(pos - 170, len(part) - 530))
                part = part[start : start + 530].strip()
            score = len(query & words(part)) + 0.35 * len(query & words(title)) + 0.45 / (1 + rank)
            options.append((score, {"source": hit["source"], "extrait": part, "titre": title}))
    return [item for _, item in sorted(options, key=lambda pair: -pair[0])[:8]]
