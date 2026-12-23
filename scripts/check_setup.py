import sys
from importlib.util import find_spec

issues = [
    m
    for m in "fastapi sklearn streamlit httpx pytest pandas hypothesis".split()
    if not find_spec(m)
]
minimum = (3, 11)
if sys.version_info < minimum:
    issues.append("Python 3.11")
print(len(issues), "erreur(s)", issues)
sys.exit(bool(issues))
