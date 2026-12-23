import sys

from train import experience

if __name__ == "__main__":
    m, t, y = experience("--allocine" in sys.argv)
    p = m.predict_proba(t).max(axis=1)
    errors = m.predict(t) != y.to_numpy()
    print("seuil | part traitée | exactitude | renvois | erreurs évitées")
    for s in range(50, 100, 5):
        keep = p >= s / 100
        print(
            s / 100,
            round(keep.mean(), 3),
            round(1 - errors[keep].mean(), 3) if keep.any() else "-",
            int(sum(~keep)),
            int(sum(errors & ~keep)),
        )
