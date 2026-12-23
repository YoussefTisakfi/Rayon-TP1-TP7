# Propriétés à vérifier avec Hypothesis
Les tests de propriétés avec Hypothesis vérifient deux invariants. Tout texte de 1 à 2 000 caractères contenant au moins un caractère non blanc doit recevoir HTTP 200 avec une étiquette valide et un score entre 0 et 1. Un texte composé uniquement de blancs doit recevoir HTTP 422 avec la liste des erreurs.
# Erreur franche du jeu d’or
Conserver chaque erreur franche dans le jeu d’or, analyser sa cause et tenter de la corriger. Si elle persiste, inscrire la raison dans erreur_connue et utiliser xfail(strict=True). Une abstention est comptée séparément.
# Abstention
Quand la confiance est inférieure au seuil de 0,60, l’API renvoie INDETERMINE avec le score. Un conseiller relit alors l’avis. Le bilan doit distinguer les avis relus des décisions automatiques incorrectes.
# Pannes et couverture
Un service lancé qui perd son modèle répond 503. Une exception de prédiction donne 500 sans diffuser le détail interne. La suite impose au moins 95 % de couverture des instructions du module api.
