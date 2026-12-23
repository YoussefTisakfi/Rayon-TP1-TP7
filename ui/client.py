import os

import httpx
from dotenv import load_dotenv

load_dotenv()
URL = os.getenv("API_URL", "http://127.0.0.1:" + os.getenv("API_PORT", "8000")).rstrip("/")


def call(path, body=None):
    try:
        r = httpx.request(
            "GET" if body is None else "POST",
            URL + path,
            json=body,
            timeout=260 if "/rag/" in path else 8,
        )
    except httpx.RequestError as exc:
        raise ValueError("API injoignable. Vérifiez le serveur et le port.") from exc
    if r.status_code == 422:
        raise ValueError("Saisie refusée. Vérifiez la longueur et le contenu.")
    if r.status_code == 503:
        raise ValueError("Service indisponible. Vérifiez le modèle et ses dépendances.")
    if not r.is_success:
        raise ValueError("Le serveur a rencontré une erreur.")
    return r.json()


def analyse(text):
    try:
        data = call("/predict", {"text": text})
        return {"text": text, "verdict": data["label"], "score": data["score"], "erreur": ""}
    except ValueError as exc:
        return {"text": text, "verdict": "ERREUR", "score": None, "erreur": str(exc)}
