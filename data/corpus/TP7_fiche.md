# Recherche locale
Les titres structurent les passages de 150 mots avec un chevauchement de 20 mots. Les vecteurs sont indexés dans Chroma. Après modification du corpus, lancer python -m rag.ingest.
# Contrôle des réponses
Le seuil RAG_SEUIL écarte une question trop éloignée. Le modèle local peut refuser une question sans preuve. Chaque extrait doit apparaître littéralement dans le passage identifié par sa source. Une citation exacte ne garantit pas la justesse de l'interprétation.
