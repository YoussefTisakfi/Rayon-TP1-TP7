# TP7 · Citations vérifiables avec Ollama

## Résultats du 23 décembre 2026

Sur le jeu de réglage, les onze questions du cours ont obtenu onze extraits exacts du TP attendu. Les trois demandes hors sujet ont été rejetées. Le résultat est plus modeste sur sept questions complémentaires, dont quatre obtiennent une réponse pertinente. La présence d’une phrase dans une source ne garantit pas que cette phrase répond à la question.

| Série | Questions du cours | Réponses avec citation | Refus du cours | Hors sujet refusés |
|---|---:|---:|---:|---:|
| Version initiale avec les énoncés | 11 | 1 | 10 | 3/3 |
| Sélection par numéro avec les mêmes énoncés | 11 | 4 | 7 | 3/3 |
| Version publique avec fiches et consigne révisée | 11 | 11 | 0 | 3/3 |
| Contrôle complémentaire de la version publique | 7 | 5 | 2 | 2/2 |

Les deux premières lignes documentent les essais sur le poste local. Les énoncés du professeur et les traces qui en reproduisent des extraits ne sont pas redistribués sur GitHub. Les fiches ont été rédigées en connaissant les questions initiales. Le dernier essai principal change le corpus, la consigne et le seuil. Il ne permet donc pas d’attribuer tout le progrès au seul changement de code.

## Correction et vérification

La première version demandait au modèle de recopier des passages et leur identifiant. Les citations imprécises étaient alors rejetées. Le nouveau moteur extrait des fragments du texte indexé et les classe selon les termes de la question et leur rang dans la recherche. Il soumet au maximum huit extraits à Qwen. Une première formulation de la consigne sur les fiches a conduit à onze abstentions. Présenter chaque passage sur un bloc distinct puis poser la question en dernier a permis au modèle de sélectionner les passages pertinents.

Le modèle peut choisir zéro pour s’abstenir ou renvoyer un numéro. La validation interdit les booléens, indices négatifs, champs inattendus et numéros absents. Le serveur reconstruit le texte et la source à partir du fragment choisi, puis contrôle la présence littérale de la citation. Le mode de réponse est extractif. Le client affiche le nom de la fiche et un numéro lisible à partir de 1. Les identifiants techniques commencent à 0. L'ancien format JSON reste accepté sous contrôle de la source et de l’extrait.

Le test tests/test_citations.py relit les sept documents, reconstruit les passages et vérifie chaque citation enregistrée. Par exemple, TP2_fiche.md@1 indique que le F1 macro doit dépasser 0,85. L’ancien modèle confondait ce seuil et le résultat de démonstration de 0,879.

## T0 à T3 · Poste et modèle

Les sept vérifications de verif_tp7.py ont réussi. Le serveur local Ollama 0.40.25 utilise qwen2.5:3b, un contexte de 4 096 tokens et un placement GPU à 100 % selon ollama ps. L’encodage CPU utilise IBM Granite embedding 107m multilingual en 384 dimensions, PyTorch 2.16.0+cpu, sentence-transformers 5.7.0 et ChromaDB 1.5.9. La température est fixée à zéro.

Les [trois appels du premier essai](mesures/latence.json) ont pris 21,955 s au démarrage puis 2,484 et 2,458 s. Le [contrôle JSON final](mesures/ollama.json) renvoie « Le vélo est vert. » avec sa source A en 2,369 s. Les [similarités](mesures/similarites.json) sont de 0,9375 entre deux formulations sur la bicyclette et de 0,5430 et 0,5667 avec une phrase sur une tisane.

## T4 et T5 · Recherche vectorielle

| Fenêtre | Passages | Indexation | Recherche médiane | Rappel@4 | Minimum interne | Maximum externe |
|---|---:|---:|---:|---:|---:|---:|
| [90 mots](mesures/recherche_90.json) | 24 | 0,653 s | 9,58 ms | 11/11 | 0,66316 | 0,56589 |
| [150 mots](mesures/recherche_150.json) | 24 | 0,105 s | 9,03 ms | 11/11 | 0,66316 | 0,56589 |

Les sections sont plus courtes que les deux fenêtres. Le chevauchement de 20 mots n’intervient donc pas dans ce corpus. Les deux essais ont réutilisé la collection sans retirer de passages. Les durées ne prouvent pas que la fenêtre de 150 mots accélère l’indexation. Avec les énoncés initiaux, la fenêtre de 150 mots produisait 80 passages et le bon fichier apparaissait parmi les quatre premiers résultats dans 9 cas sur 11.

## T6 et T7 · API, seuil et généralisation

Le seuil de la version publique est de 0,65. Les scores extrêmes de la série de réglage laissent une marge très faible du côté des questions internes. La route stats renvoie 24 passages. Une question de deux caractères reçoit HTTP 422. Les [14 requêtes](mesures/evaluation.json) passent par FastAPI TestClient, Chroma et Ollama réels. Les onze réponses internes ont pris entre 2,394 s et 2,479 s. Pour les trois refus avant l’appel au modèle, la latence se situe entre 14 et 16 ms.

Le [contrôle complémentaire](mesures/controle.json) a été exécuté sur le serveur HTTP local avec neuf nouvelles questions après le réglage. Les réponses sur la confidentialité, la santé du service, la colonne CSV et le montage des poids sont pertinentes. La question sur la panne de prédiction reçoit un extrait du TP3 sur les routes, alors que la réponse attendue est HTTP 500 dans le TP4. La part réservée au test et la mise à jour du corpus entraînent une abstention. Les deux demandes hors sujet sont refusées. Ces résultats invitent à vérifier aussi la pertinence de la citation.

## T8 · Nettoyage et ajout d’un document

Le [test d’injection dans une copie temporaire](mesures/experiences.json) a comparé le même passage sans puis avec retrait des commentaires HTML. Sans nettoyage, la réponse extractive reproduit le commentaire parasite avec la phrase utile. Avec nettoyage, seul « Le repère de contrôle est bleu. » reste visible. Les scores respectifs sont 0,76327 et 0,79907. Cette protection reste limitée aux commentaires HTML.

L’ajout de TP5_complement.md permet de citer la limite de 100 avis par fichier CSV. Une réindexation après le retrait des documents d’essai a supprimé deux passages. Le compteur est revenu à 24 et la recherche TP0 est vide.

## Reproduction

Depuis la racine, suivre le README pour installer les dépendances et démarrer Ollama. Les commandes de mesure remplacent les traces correspondantes. Garder une copie avant de les relancer. La dernière commande nécessite le serveur local sur le port 8000.

    python verif_tp7.py
    python -m scripts.mesures_tp7
    python -m pytest -q tests/test_rag.py tests/test_citations.py
    python scripts/controle_rag.py
