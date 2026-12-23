# pharmacie

## Besoin en une phrase

Éviter qu’une ordonnance incomplète passe au stade de préparation.

## Utilisateur final

Le pharmacien valide les alertes au comptoir.

## Approche retenue

- [x] Règles métier
- [ ] RAG
- [ ] Machine learning
- [ ] IA générative seule

## Justification

Les champs requis sont déterministes. Une alerte doit nommer la règle (b) et une omission a un coût élevé (d).

## Données nécessaires et leur origine

Liste des champs validée par l’officine et exemples fictifs de formulaires.

## Métrique de succès et seuil d’acceptation

Détecter 100 % des champs requis manquants sur un jeu de contrôle par type de formulaire.

## Conséquence d’une erreur et validation humaine prévue

Une omission peut laisser passer un dossier incomplet. Le pharmacien relit chaque dossier avant validation.

## Risques éthiques ou de confidentialité

Ne conserver aucun nom dans les journaux et limiter l’accès aux personnes habilitées.
