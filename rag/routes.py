from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict, Field

from . import engine

router = APIRouter(prefix="/v1/rag")


class Query(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    question: str = Field(min_length=5, max_length=500)
    k: int = Field(default=4, ge=1, le=10)
    tp: str | None = Field(default=None, pattern="^TP[1-7]$")


def run(action, *args):
    try:
        return action(*args)
    except Exception:
        raise HTTPException(503, "Vérifiez l'index, les dépendances RAG et Ollama.") from None


@router.post("/ask")
def ask(body: Query):
    return run(engine.ask, body.question, body.k, body.tp)


@router.get("/stats")
def stats():
    return run(engine.stats)


@router.post("/ingest")
def ingest():
    return run(engine.index)
