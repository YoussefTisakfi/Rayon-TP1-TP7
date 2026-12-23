import sys
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sentiment_app.predict import charger_modele, predict

__all__ = ["predict", "charger_modele"]
if __name__ == "__main__":
    print(predict(" ".join(sys.argv[1:])))
