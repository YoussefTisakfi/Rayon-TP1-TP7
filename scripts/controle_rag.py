"""Questions complémentaires à soumettre au serveur local après son démarrage."""

import json
from pathlib import Path

import httpx

cases = [
    ("Comment traiter les données de santé à la pharmacie ?", "TP1"),
    ("Quelle part des avis réserve-t-on pour tester le modèle ?", "TP2"),
    ("Quel est le rôle de GET /health ?", "TP3"),
    ("Quel code HTTP indique une panne pendant la prédiction ?", "TP4"),
    ("Quelle colonne doit contenir le fichier importé ?", "TP5"),
    ("Où est monté le modèle dans le conteneur ?", "TP6"),
    ("Que faire après modification du corpus ?", "TP7"),
    ("Qui a composé la neuvième symphonie ?", None),
    ("Quelle est la vitesse maximale d'un guépard ?", None),
]
if __name__ == "__main__":
    rows = []
    for question, target in cases:
        response = httpx.post(
            "http://127.0.0.1:8000/v1/rag/ask", json={"question": question}, timeout=150
        )
        response.raise_for_status()
        data = response.json()
        rows.append({"question": question, "tp": target, **data})
        print(question, data["reponse"], flush=True)
    Path("docs/mesures/controle.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf8"
    )
