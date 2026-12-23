from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from rag.routes import router

from .model import SentimentClassifier
from .schemas import Avis, PredictResponse


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.model = SentimentClassifier()
    try:
        yield
    finally:
        app.state.model = None


app = FastAPI(title="Rayon • Atelier vélo", lifespan=lifespan)
app.include_router(router)


def ready() -> SentimentClassifier:
    model = getattr(app.state, "model", None)
    if model is None:
        raise HTTPException(503, "Modèle indisponible")
    return model


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "model": ready().name}


@app.post("/predict")
def classify(body: Avis) -> PredictResponse:
    model = ready()
    try:
        return PredictResponse(**model.predict(body.text))
    except Exception:
        raise HTTPException(500, "Analyse impossible") from None
