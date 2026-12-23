# Présentation d’un lot CSV
Pour présenter un lot CSV, afficher un tableau avec une ligne par avis, son verdict, son score et toute erreur éventuelle. Ajouter un graphique récapitulatif par verdict et proposer le téléchargement des résultats au format CSV.
# Importation de fichiers
Dans Rayon, le fichier doit être en UTF-8 et contenir une colonne text. Les fichiers vides et les lots de plus de 100 lignes sont refusés. Les avis sont analysés successivement par l’API.
# Interface du conseiller
Streamlit contacte le service par HTTP. La page signale une saisie refusée, une panne réseau ou un modèle indisponible. Un avis incertain déclenche un message de relecture humaine.
