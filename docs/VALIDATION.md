# Bilan des vérifications

Exécution locale sous Windows avec Python 3.11.9. Les mesures portent sur cette implémentation générée avec l’aide de l’IA. Elles ne constituent pas les observations personnelles de l’étudiant.

| Contrôle | Résultat |
|---|---|
| Jeu de démonstration | 290 lignes uniques, deux classes de 145, puis 36 exemples supplémentaires pour l’entraînement seul |
| Suite complète hors dépôt Git | 142 réussites, 3 tests Git ignorés en l’absence d’historique |
| Couverture des instructions de api/ | 61/61 |
| Tests API et conformité TP6 | 32 réussites |
| Tests TP7 simulés | 15 contrôles simulés et 7 tests de citations réussis |
| Serveurs locaux FastAPI et Streamlit | 9/9 sur ports temporaires, hors Docker |
| Ruff et mypy api | Aucun diagnostic final |
| Paquet Python | Construction de la roue réussie |
| Compose | API et UI healthy, réception 9/9, MLflow HTTP 200 |

Une alerte de dépréciation de Starlette concerne l’alias BlockingPortal d’AnyIO. Les tests de page utilisent AppTest. Les rapports TP6 et TP7 détaillent les mesures réelles, dont le diagnostic 7/7 et les limites de la génération. Le contrôle Git a été adapté pour le travail individuel et exige au moins un auteur. La consigne initiale de deux membres reste à confirmer avec l’enseignant. Le téléchargement CSV manuel et le crochet Git restent à vérifier. Les résultats du jeu d’or devront changer avec les avis rédigés par l’étudiant.
