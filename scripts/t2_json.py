from rag.engine import generate

print(generate("De quelle couleur est le vélo ?", [{"source": "A", "texte": "Le vélo est vert."}]))
