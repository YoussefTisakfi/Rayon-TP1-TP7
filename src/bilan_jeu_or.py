import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from api.model import SentimentClassifier

m = SentimentClassifier()
counts = Counter()
with open("data/jeu_or.csv", encoding="utf8") as f:
    for row in csv.DictReader(f):
        label = m.predict(row["text"])["label"]
        counts[
            "correct"
            if label == row["attendu"]
            else "abstention"
            if label == "INDETERMINE"
            else "erreur"
        ] += 1
        print(label, row["text"])
print(counts)
