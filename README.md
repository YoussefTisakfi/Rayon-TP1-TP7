# Rayon · Atelier vélo

Application pédagogique d’analyse des retours d’une boutique de cycles et assistant documentaire local. Le conseiller peut traiter un avis, importer un CSV et transmettre les cas ambigus à une personne.

## Origine et périmètre

Projet de référence développé avec l’aide de l’IA à partir des consignes de TP du cours d’A. Larhlimi présentes dans une archive partagée. Pour le TP7, seule une synthèse était disponible. Le dépôt contient une nouvelle implémentation, des avis synthétiques et sept fiches de révision originales. Les énoncés du cours ne sont pas publiés. Le jeu d’or fourni reste un exemple à remplacer par des avis personnels.

## Mesures sur le PC

[TP6 · Docker](docs/RAPPORT_TP6.md) · [TP7 · Ollama](docs/RAPPORT_TP7.md) · [Traces JSON](docs/mesures/)

Les services Compose de test ont été arrêtés. Les commandes de mesure remplacent les traces correspondantes. Conserver une copie avant de refaire les essais.

## Démarrage sous Windows

Extraire tout le ZIP, ouvrir PowerShell dans le dossier contenant ce README. Utiliser Python 3.11. Le modèle est généré localement, conformément au TP6.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/check_setup.py
.\.venv\Scripts\python.exe src/make_demo.py
.\.venv\Scripts\python.exe src/train.py
.\.venv\Scripts\python.exe -m uvicorn api.main:app --port 8000
~~~

Le script scripts/setup.ps1 regroupe les cinq premières commandes. Sur Linux ou macOS utiliser sh scripts/setup.sh. Dans un deuxième terminal du même dossier, laisser tourner le premier serveur et lancer la page.

~~~powershell
.\.venv\Scripts\python.exe -m streamlit run ui/app.py
~~~

Ouvrir [Rayon](http://localhost:8501) et [la documentation API](http://127.0.0.1:8000/docs). Essayer « la pompe fuit », « le panier est solide » et « zzqx ». Pour le lot, sélectionner data/avis_exemple.csv.

## TP1 · Travail individuel

Ce projet est déclaré en **mode individuel** sous le compte GitHub YoussefTisakfi. L’énoncé du TP1 prévoit un binôme et un commit par membre. Le contrôle adapté vérifie au moins un auteur Git dans ce dépôt. Une exécution réussie dans ce mode ne valide pas la consigne initiale de travail en binôme. L’accord de l’enseignant pour cette adaptation reste à confirmer.

Le réglage `mode = "individuel"` figure dans la section `[tool.rayon]` de pyproject.toml. Le mode `binome`, appliqué aussi en l’absence de réglage, requiert au moins deux adresses d’auteur distinctes. Les trois contrôles Git nécessitent un historique et sont ignorés dans un ZIP sans dépôt. Les fiches sont dans docs/cadrage. Ne jamais ajouter .env, .venv ou les modèles binaires.

Dans les commandes suivantes, activer l’environnement dans chaque nouveau terminal avec `.\.venv\Scripts\Activate.ps1` ou remplacer python par le chemin utilisé plus haut. requirements.lock est le relevé Windows de la partie hors RAG. Utiliser python -m pip freeze pour régénérer ce relevé sur le poste de travail.

## TP2 à TP5 · Expériences et qualité

~~~powershell
python src/evaluate.py
python src/predict.py "La pompe fuit"
python src/courbe_seuil.py
python src/bilan_jeu_or.py
python -m pytest -q --cov=api --cov-report=term-missing --cov-fail-under=95
ruff check .
mypy api
python -m pip install -e .
sentiment predict "Le casque est parfait"
python -m build --wheel
~~~

Dans le dépôt Git, exécuter pre-commit install puis pre-commit run --all-files. Tester le refus d’un import inutilisé sur une branche de travail. La suite vérifie le projet final. Les nombres de tests intermédiaires des kits ne sont pas reproduits à l’identique.

**Allociné** — Arrêter l’API. Les commandes avec --allocine téléchargent le jeu public et peuvent prendre plusieurs minutes. Revenir à la démonstration avant les tests et relancer l’API. Le script d’évaluation doit utiliser la même source que le modèle enregistré.

~~~powershell
python src/train.py --allocine
python src/evaluate.py --allocine
python src/train.py
~~~

**Travail personnel du TP4** — Remplacer les exemples de data/jeu_or.csv par 20 avis personnels dont cinq difficiles. Conserver les erreurs, indiquer leur cause dans erreur_connue après analyse et actualiser docs/semaine4.md. Les erreurs déclarées utilisent le mode strict. Pour les deux cas corrigés, decision_requise vaut oui afin de vérifier le verdict exact, y compris en cas de baisse de confiance. Les 36 avis de data/avis_contrastes.csv enrichissent seulement l’entraînement du modèle de démonstration.

## TP6 · Conteneurs

Démarrer Docker Desktop et arrêter les serveurs locaux qui occupent 8000 et 8501. Créer .env à partir de .env.example s’il manque. La pile monte le dossier models en lecture seule. Charger uniquement un modèle produit localement. MODEL_PATH désigne le chemin du fichier dans l’API et MODEL_FILE son nom dans Compose.

~~~powershell
if (!(Test-Path .env)) { Copy-Item .env.example .env }
python scripts/contexte_tp6.py
python scripts/mesures_tp6.py
docker build -t sentiment-api:tp6 .
docker run --rm -d --name rayon-manuel -p 127.0.0.1:8001:8000 --mount "type=bind,source=$PWD/models,target=/srv/models,readonly" sentiment-api:tp6
~~~

Attendre que le service réponde avant de poursuivre.

~~~powershell
Invoke-RestMethod http://127.0.0.1:8001/health
docker stop rayon-manuel
docker compose up --build -d --wait
docker compose ps
docker compose exec api id
docker compose exec api sh -c 'test ! -e .env && test ! -d .venv'
python scripts/smoke_test.py
python -m pytest -q tests/test_api.py tests/test_tp6_conformite.py
docker compose --profile tracking up -d mlflow
docker compose --profile tracking down
~~~

Les mesures sur le PC figurent dans [le rapport TP6](docs/RAPPORT_TP6.md). Créer le tag tp6 sur le commit réellement validé. La pile légère ne contient pas Chroma ni les modèles du cours.

## TP7 · Assistant en local

Utiliser le même dossier avec Compose arrêté. L’installation additionnelle peut occuper plusieurs Go. Lancer Ollama, puis exécuter les commandes ci-dessous. Laisser HF_HUB_OFFLINE à 0 pour le premier téléchargement. Le serveur RAG doit rester local, ses routes de réindexation sont sans authentification.

~~~powershell
ollama pull qwen2.5:3b
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements-rag.txt
python verif_tp7.py
python -m scripts.t1_appel
python -m scripts.t2_json
python -m scripts.t3_similarites
python -m rag.ingest
python -m scripts.t5_recherche "Quel profil active MLflow ?" TP6
python -m rag.eval --recherche
python -m rag.eval
python -m uvicorn api.main:app --port 8000
~~~

Dans un autre terminal activé, lancer `python -m streamlit run ui/rag_app.py --server.port 8502`. Voir [le rapport TP7](docs/RAPPORT_TP7.md) pour les mesures, les limites des citations et les expériences. Valider le tag tp7 après vérification. Le dépôt public permet de consulter les sources. Les serveurs décrits ici restent locaux.

## Repères

| Dossier | Fonction |
|---|---|
| src, sentiment_app | Données, entraînement, mesures et paquet de prédiction |
| api, ui | Contrat HTTP et pages Streamlit |
| rag, llm | Recherche, génération, validation des réponses |
| docs, tests, scripts | Comptes rendus, contrôles et outils |
| data/corpus | Sept fiches de révision originales |

Consulter [le bilan de validation](docs/VALIDATION.md) avant toute remise.
