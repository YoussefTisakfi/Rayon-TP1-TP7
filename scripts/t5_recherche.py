import sys

from rag.engine import search

for hit in search(sys.argv[1], tp=sys.argv[2] if len(sys.argv) > 2 else None):
    print(hit)
