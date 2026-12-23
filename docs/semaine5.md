# TP5 · Trois vérifications de l’interface

Les formulations exactes des trois questions ne figurent pas dans l’énoncé disponible. Voici les points vérifiés avec le client HTTP, AppTest et le test local sur deux serveurs.

## Où s’effectue le calcul ?

La page appelle /health puis /predict. Elle reçoit un verdict et une confiance, sans charger le modèle. Le client lit API_URL, ce qui permet de choisir un serveur local ou le service api de Compose.

## Que voit le conseiller en cas de doute ou de panne ?

« zzqx » produit une abstention sur le serveur local. AppTest vérifie l’avertissement de relecture. Les simulations du client distinguent la saisie refusée (422), le modèle indisponible (503), une erreur serveur et l’absence de connexion. Aucune de ces pannes ne devient un avis négatif.

## Comment suivre un lot ?

Importer data/avis_exemple.csv, puis comparer le tableau et le graphique avec le fichier exporté. Chaque ligne garde une éventuelle erreur. Le traitement séquentiel limite les appels simultanés mais ralentit les gros lots, d’où la limite de 100 lignes. La manipulation du téléchargement dans un navigateur reste à confirmer.
