from rag.engine import encoder

v = encoder().encode(
    ["Le vélo roule vite", "La bicyclette est rapide", "Préparer une tisane"],
    normalize_embeddings=True,
)
print(v @ v.T)
