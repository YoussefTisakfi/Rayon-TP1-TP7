# Profil MLflow sous Compose
Le profil tracking active MLflow. La commande docker compose --profile tracking up -d mlflow lance le suivi des expériences sur le port local 5000. Les résultats persistent dans un volume dédié.
# Mesure du cache pendant la reconstruction
La reconstruction avec cache mesure le temps nécessaire après modification d’un commentaire dans le code. L’objectif est de rester sous cinq secondes et de voir CACHED pour l’installation des dépendances. Copier le manifeste avant le code permet cette réutilisation.
# Communication entre conteneurs
Le client utilise http://api:8000 sur le réseau interne. Dans le conteneur, le serveur écoute sur 0.0.0.0 pour recevoir le trafic transféré. Le port publié sur Windows est limité à 127.0.0.1.
# Déploiement des poids
Le modèle est monté en lecture seule sous /srv/models. Le remplacement du fichier ne demande pas de reconstruire l’image, mais l’API doit redémarrer pour recharger les poids.
