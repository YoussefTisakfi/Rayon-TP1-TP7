# TP4 · Ce que couvrent les tests

## Avant et après

Les 12 contrôles HTTP de départ couvraient 56 instructions sur 61, soit 92 % après arrondi. Le premier rapport indiquait les lignes 25 et 39–40 de main.py (service indisponible et exception interne), 20 de model.py (classes inattendues) et 14 de schemas.py (espaces seuls). Les imports ont ensuite été réordonnés. La suite étendue atteint 61/61 dans api/, sans exclusion. Les routes du cours sont dans rag/ et restent hors de ce pourcentage.

## Défauts et contrôles

Le test de panne échouait après le retrait du modèle. La restauration de l’attribut dynamique de Starlette laissait l’état sans modèle. Une fixture locale redémarre maintenant l’API pour chaque cas d’intégration.

Cette implémentation inclut dès le départ deux protections du TP. Une chaîne composée d’espaces passe une simple vérification de longueur. Le validateur la refuse avec la liste detail standard au lieu d’une erreur texte distincte, ce qui simplifie l’affichage. Les deux pannes simulées lèvent RuntimeError et ValueError après validation. Toutes deux donnent 500 sans révéler le message interne. Les tests de propriété explorent les entrées Unicode et les blancs.

## Seuil

| Seuil | Réponses | Exactitude des réponses | Relectures | Erreurs évitées |
|---|---:|---:|---:|---:|
| 0,50 | 100 % | 87,9 % | 0 | 0 |
| 0,60 | 87,9 % | 96,1 % | 7 | 5 |
| 0,65 | 84,5 % | 100 % | 9 | 7 |

Avec un objectif de relecture limité à environ un avis sur huit, 0,60 envoie 7/58 avis au conseiller. Cette contrainte est une hypothèse de conception. À 0,65 on écarte aussi les deux erreurs restantes sur cet échantillon. Il faudra confirmer le réglage sur des avis indépendants car la courbe a été consultée sur le test. Le mot « zzz » donne un vecteur nul et une confiance de 0,5116 issue de l’interception de la régression.

## Jeu d’exemple

Le premier modèle rendait 17 décisions justes, une abstention et deux erreurs. Après enrichissement de l’entraînement, on obtient **19 décisions justes, une abstention et aucune erreur franche** sur les mêmes 20 avis. Le commentaire ironique sur la crevaison reste à relire.

| Cas | Ancien verdict | Nouveau verdict | Confiance actuelle |
|---|---|---|---:|
| Casque loin d’être parfait | Positif | Négatif | 75,46 % |
| Montage impossible suivi d’une réparation gratuite | Négatif | Positif | 63,32 % |

Les textes et les étiquettes attendues sont inchangés. Pour ces deux régressions, la colonne decision_requise vaut oui et le test refuse aussi une abstention. Le jeu a guidé la mise au point des exemples de négation et de dépannage. Ce bilan décrit une vérification de régression et ne mesure pas la performance sur de nouveaux avis.

## Analyse statique

Avant correction, Ruff signalait 15 remarques avec le profil initial du poste, principalement sur les imports. Mypy relevait une fonction ask encore absente. Aucun des deux ne détectait le problème d’état entre requêtes. Le profil final du dépôt fixe les règles Ruff. Les deux commandes passent. Un retour non typé peut masquer une étiquette invalide. upper() produit un str quelconque, tandis que le dictionnaire typé contraint chaque valeur au Literal du contrat.
