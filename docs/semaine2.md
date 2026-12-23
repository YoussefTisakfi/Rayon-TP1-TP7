# TP2 · Quand deux indices se contredisent

Sur les 58 avis synthétiques réservés au test, les sept erreurs concernent des phrases mitigées, dont trois réclamations prises pour des avis positifs et quatre erreurs inverses.
Dans « je suis très satisfait, mais au final la lumière est faible », les mots du début l’emportent sur la déception finale.
Les unigrammes et bigrammes identifient bien des expressions locales, mais la régression ne donne pas systématiquement la priorité à la proposition qui suit « mais ».

| Corpus | Test | F1 macro | Rappel négatif |
|---|---:|---:|---:|
| Rayon | 58 | 0,8793 | 0,8966 |
| Allociné, partition validation redécoupée | 3 983 | 0,92 | 0,90 |

Les valeurs Allociné sont arrondies au centième. Les doublons exacts sont écartés avant le découpage stratifié 80/20 de graine 42. Le vectoriseur apprend uniquement sur le lot d’entraînement. Les mêmes tournures réapparaissent dans plusieurs contextes synthétiques, ce qui facilite le test. Les domaines diffèrent, donc le résultat cinéma ne mesure pas la qualité du tri en boutique.

Matrice de Rayon, lignes réelles puis colonnes prédites dans l’ordre négatif, positif.

| Réel | Négatif | Positif |
|---|---:|---:|
| Négatif | 26 | 3 |
| Positif | 4 | 25 |
