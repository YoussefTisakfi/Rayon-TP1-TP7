FROM python:3.11-slim
WORKDIR /srv
COPY requirements-ui.txt .
RUN pip install --no-cache-dir -r requirements-ui.txt && useradd -m appuser
COPY ui ui
COPY .streamlit .streamlit
USER appuser
EXPOSE 8501
HEALTHCHECK --interval=10s --timeout=5s CMD python -c "import urllib.request as u;u.urlopen('http://127.0.0.1:8501/_stcore/health')"
CMD ["python","-m","streamlit","run","ui/app.py","--server.address=0.0.0.0","--server.headless=true"]
