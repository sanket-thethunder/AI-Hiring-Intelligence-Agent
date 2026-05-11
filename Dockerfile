FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends build-essential curl && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml README.md ./
RUN pip install --upgrade pip && pip install ".[dev]"

COPY src ./src
COPY scripts ./scripts
COPY configs ./configs

ENV PYTHONPATH=/app/src

CMD ["uvicorn", "hiring_agent.api.main:app", "--host", "0.0.0.0", "--port", "8010"]

