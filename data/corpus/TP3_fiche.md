# Chargement du modèle au démarrage
Charger le modèle une seule fois au démarrage de l’API évite de relire le fichier à chaque requête. Une absence ou une incompatibilité du modèle empêche le lancement et signale la panne avant de recevoir des avis.
# Contrat de prédiction
POST /predict attend un objet JSON contenant un champ text. La réponse renvoie le verdict et sa confiance entre 0 et 1. GET /health indique si le service est prêt et précise le nom du modèle.
# Requête invalide
Le code HTTP 422 signale un champ text absent, de type incorrect ou vide. Un client peut lire la liste detail et utiliser la localisation et le message de chaque erreur pour corriger la saisie.
