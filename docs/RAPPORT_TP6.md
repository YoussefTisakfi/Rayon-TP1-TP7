# TP6 · Du premier build au service vérifié

## Résultat

Le 23 décembre 2026, sur le poste Windows du projet, les neuf contrôles de réception passent avec l’API et Streamlit sous Docker Compose. MLflow répond sur le port 5000. Les mesures ont été réalisées par l’assistant sur ce PC et peuvent être reproduites avec les commandes du README.

## Environnement et incident de démarrage

La première tentative a renvoyé « Docker Desktop is unable to start ». Windows indiquait que WSL était absent. Après installation autorisée de WSL 3.0.5.0 avec WSL 2 par défaut et le noyau 6.18.58.1-1, le serveur Docker 29.10.2 a répondu. Aucune distribution utilisateur supplémentaire ni aucun redémarrage du PC n’ont été nécessaires.

## Mesures des constructions

Le script scripts/mesures_tp6.py a construit chaque variante dans une copie isolée puis ajouté un commentaire à api/main.py avant une deuxième construction. Les durées incluent le transfert, le téléchargement éventuel, la construction et l’export de l’image. Chaque case provient d’un seul essai. Les téléchargements simultanés et les couches déjà présentes influencent ces temps. Les premiers builds ne constituent donc pas un comparatif à cache vide.

| Variante | Contexte initial | Premier build | Après commentaire | Cache pip au second build | Taille en Mo |
|---|---:|---:|---:|---|---:|
| v1 · copie globale | 12,82 ko | 64,56 s | 40,19 s | Non | 602,57 |
| v2 · dépendances séparées | 12,62 ko | 98,44 s | 2,47 s | Oui | 602,67 |
| v3 · deux étapes | 12,74 ko | 80,26 s | 2,42 s | Oui | 586,07 |

Les tailles sont exprimées en millions d’octets d’après docker image inspect. Le contexte du second build est de 1,83 ko pour v1 et 1,80 ko pour v2 et v3. Le relevé [docker.json](mesures/docker.json) précède la correction d’import décrite ci-dessous. La v2 et la v3 corrigées pèsent respectivement 602 671 260 et 586 071 080 octets. Les deux variantes optimisées respectent l’objectif de reconstruction en moins de cinq secondes.

## Essai manuel et correction

Le premier lancement de v2 a échoué avec « ModuleNotFoundError: No module named 'httpx' ». Le modèle était bien monté dans /srv/models. Le client du modèle de langage importait httpx dès le démarrage, même quand seules les prédictions d’avis étaient sollicitées. L’import a été déplacé dans la fonction chat. La v2 reconstruite a atteint l’état healthy sur le port temporaire 18091. GET /health a répondu avec le statut ok et le modèle Rayon · TF-IDF / logistique.

## Réception sous Compose

| Service | Port local | Observation |
|---|---:|---|
| api | 8000 | healthy, utilisateur appuser, UID 1000 |
| ui | 8501 | healthy, utilisateur appuser, UID 1000 |
| mlflow | 5000 | profil tracking, GET /health a renvoyé HTTP 200 |

Compose a attendu que l’API soit saine. Le conteneur UI a démarré 5,73 s après celui de l’API. Un appel à http://api:8000/health depuis l’interface a retourné le même modèle. Les contrôles dans /srv ont confirmé l’absence de .env et de .venv. Les ports publiés sont limités à 127.0.0.1.

Sortie de python scripts/smoke_test.py sous Compose

    [True, True, True, True, True, True, True, True, True] 9/9

Le test contrôle la santé de l’API, la documentation, la santé de Streamlit, les trois verdicts, puis les refus du champ absent, des blancs et d’un avis de 2 001 caractères. Les 12 tests API et 20 contrôles de conformité du projet passent également.

## Q1 · Pourquoi le cache change-t-il le temps de reconstruction ?

La v1 copie le code avant pip. Un commentaire change le contenu d’une couche parente et fait rejouer l’installation. Dans la v2, seul requirements-api.txt la précède. Après modification du code, pip réutilise sa couche et la reconstruction passe de 40,19 s à 2,47 s entre les deux variantes. Une modification du manifeste invaliderait à nouveau cette couche et les suivantes.

## Q2 · Pourquoi ces adresses réseau ?

Uvicorn écoute sur 0.0.0.0 dans le conteneur pour accepter les connexions transmises par Docker. L’adresse 127.0.0.1 y désigne uniquement le conteneur lui-même. Le réseau backend fournit la résolution du nom api, vérifiée par l’appel depuis ui. Sur Windows, la publication des ports reste limitée à la boucle locale.

## Q3 · Quel gain apporte la construction en deux étapes ?

Sur les images corrigées, la v3 économise 16,60 Mo, soit environ 2,75 % de la v2. La couche qui copie /deps vers /usr/local représente à elle seule 308 Mo selon docker history. Les bibliothèques numériques restent nécessaires à l’exécution. La séparation apporte un gain plus important quand les compilateurs et les fichiers de développement peuvent rester dans la première étape.

## Q4 · Pourquoi monter le modèle en lecture seule ?

Le montage permet de remplacer le modèle sans reconstruire l’image et de déployer la même image avec plusieurs jeux de poids. En contrepartie, le fichier doit exister au bon emplacement et ses versions doivent rester compatibles avec les bibliothèques. Un déploiement hors ligne exigeant un retour précis à une version donnée pourrait préférer une image incluant le modèle.

## Q5 · Que protège le filtrage du contexte ?

L’essai scripts/contexte_tp6.py a envoyé deux copies isolées contenant un faux .env, un échantillon factice de 2 Mio et le manifeste de dépendances. BuildKit a annoncé 2,10 Mo sans filtre et 348 octets avec les exclusions. Le détail figure dans [contexte.json](mesures/contexte.json). La copie globale aurait pu exposer un secret dans une couche et envoyer des données client au moteur. Les secrets réels doivent être fournis à l’exécution par un gestionnaire de secrets ou par un montage en lecture seule.
