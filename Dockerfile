FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 \
    TELERAG_CORPUS=/app/corpus TELERAG_CACHE=/app/.cache \
    FASTEMBED_CACHE_PATH=/app/.models
WORKDIR /app

COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-cache-dir .

COPY corpus ./corpus
# Bake the embedding and reranking models into the image so the container starts offline.
RUN python -c "from telerag.pipeline import RAGPipeline; p = RAGPipeline(); p.retrieve('warm up', mode='hybrid_rerank')"

RUN useradd --create-home app && chown -R app /app
USER app
EXPOSE 8000
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1
CMD ["uvicorn", "telerag.api:app", "--host", "0.0.0.0", "--port", "8000"]
