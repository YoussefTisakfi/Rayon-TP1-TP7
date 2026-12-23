# Séparation des données et vectorisation
Il faut séparer les données avant la vectorisation pour éviter une fuite du jeu de test. Le vocabulaire et les fréquences documentaires de TF-IDF sont appris uniquement sur les textes d’entraînement. Le test évalue ainsi des exemples jamais utilisés pour ajuster le pipeline.
# Critère demandé pour le F1 macro
Le F1 macro demandé est strictement supérieur à 0,85. La moyenne des scores F1 des deux classes donne le même poids aux avis positifs et négatifs. Un score observé pendant une démonstration ne remplace pas ce seuil.
# Contrôle des erreurs
Lire les cellules hors diagonale de la matrice de confusion permet de compter les deux types d’erreur. Il faut ensuite relire les avis mal classés, en particulier les phrases qui mélangent satisfaction et critique.
# Reproductibilité
La graine 42 fixe le découpage stratifié. Rayon conserve 20 % des avis pour le test, écarte les doublons et enregistre le vectoriseur avec la régression logistique dans un seul fichier joblib.
