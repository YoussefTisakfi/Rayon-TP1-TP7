# avis-negatifs

## Besoin en une phrase

Repérer les retours négatifs avant la prochaine tournée de rappels de la boutique vélo.

## Utilisateur final

Un conseiller trie la file de réclamations.

## Approche retenue

- [ ] Règles métier
- [ ] RAG
- [x] Machine learning
- [ ] IA générative seule

## Justification

Les conseillers peuvent annoter des exemples (a). Le coût par avis doit rester faible (c) et un négatif oublié retarde le dépannage (d).

## Données nécessaires et leur origine

Avis anonymisés et double annotation sur un échantillon. Le prototype utilise des phrases synthétiques.

## Métrique de succès et seuil d’acceptation

Viser un rappel négatif brut supérieur à 85 % et un F1 macro supérieur à 0,85 avant abstention.

## Conséquence d’une erreur et validation humaine prévue

Un client oublié risque de repartir avec un défaut. Le conseiller relit les incertains et contrôle un échantillon des positifs.

## Risques éthiques ou de confidentialité

Masquer les coordonnées et vérifier les écarts entre formulations courantes et régionales.
