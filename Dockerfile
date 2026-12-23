FROM python:3.11-slim AS build
WORKDIR /build
COPY requirements-api.txt .
RUN pip install --no-cache-dir --prefix=/deps -r requirements-api.txt
FROM python:3.11-slim
WORKDIR /srv
COPY --from=build /deps /usr/local
RUN useradd -m appuser
COPY api api
COPY rag rag
COPY llm llm
COPY sentiment_app sentiment_app
USER appuser
ENV MODEL_PATH=/srv/models/sentiment.joblib
HEALTHCHECK --interval=10s --timeout=5s --start-period=25s CMD python -c "import urllib.request as u;u.urlopen('http://127.0.0.1:8000/health')"
EXPOSE 8000
CMD ["uvicorn","api.main:app","--host","0.0.0.0","--port","8000"]
