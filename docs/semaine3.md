# TP3 · Cycle de vie du service

## Pourquoi refuser un démarrage sans modèle ?

Le test de démarrage redirige MODEL_PATH vers un fichier absent et vide le cache. La lecture lève FileNotFoundError avant que le service accepte des requêtes. Cela permet de détecter une installation incomplète dès le lancement. Le code 503 reste utile si un service déjà lancé perd son modèle, comme le vérifie test_unloaded.

## Pourquoi vérifier deux fois le texte ?

Le schéma HTTP renvoie une liste de diagnostics exploitables avec le statut 422. Une personne utilisant directement la fonction Python ou la commande sentiment passe en dehors de ce schéma. Le contrôle de la fonction empêche alors une prédiction sur du vide. Les deux utilisent strip pour inclure les tabulations et les espaces Unicode.
