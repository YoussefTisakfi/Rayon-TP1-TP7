import argparse

from .engine import index

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--taille", type=int, default=150)
    p.add_argument(
        "--vider", action="store_true", help="Les passages obsolètes sont toujours retirés."
    )
    print(index(p.parse_args().taille))
