# AI Hiring Intelligence Agent

An ATS-targeted GenAI engineering portfolio project: a multi-agent system that reads job descriptions, matches them against a candidate profile with RAG, scores fit, writes grounded cover letters, detects hallucinations, logs every decision, and exposes the workflow through FastAPI and an MCP server.

## Architecture

```mermaid
flowchart TD
    A["JD Ingestion Agent"] --> B["Profile RAG Agent"]
    B --> C["Fit Scoring Agent"]
    C --> D{"Confidence OK?"}
    D -- yes --> E["Cover Letter Agent"]
    E --> F{"Hallucination free?"}
    F -- yes --> G["Final Output"]
    D -- no --> H["Human Review Queue"]
    F -- no --> H
    A --> I["PostgreSQL + pgvector-ready storage"]
    B --> I
    C --> I
    E --> I
    I --> J["FastAPI + Streamlit"]
    I --> K["MCP Server Tools"]
```

## What It Demonstrates

- Multi-agent orchestration with LangGraph-style nodes and state transitions.
- JD ingestion, HTML parsing, structured output parsing, and embeddings.
- Profile RAG with chunking, vector retrieval, cosine search, and re-ranking.
- Fit scoring with self-consistency, confidence bands, and reasoning logs.
- Grounded cover letter generation with hallucination detection and retry logic.
- Guardrails for prompt injection, JSON parse failure, latency fallback, token overflow, and agent loops.
- Observability through node traces, latency, token estimates, and persistent logs.
- MCP server exposing tools to external AI clients.
- FastAPI, Streamlit, pytest, Ruff, mypy, Docker, Docker Compose, and GitHub Actions CI.

## Project Layout

```text
src/hiring_agent/
  agents/          JD ingestion, profile RAG, fit scoring, cover letter
  guardrails/      LLM failure mode controls
  orchestration/   LangGraph-style orchestrator and HITL escalation
  mcp_server/      MCP tools and candidate profile resource
  api/             FastAPI app
  dashboard/       Streamlit observability dashboard
  db/              SQLAlchemy schema and sessions
  services/        embeddings, LLM abstraction, tracing
tests/
  unit/            mocked/offline agent and guardrail tests
  integration/     end-to-end orchestration tests
  eval/            lightweight LLM quality checks
```

## Run Locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python scripts/seed_demo.py
python -m uvicorn hiring_agent.api.main:app --reload --host 127.0.0.1 --port 8010
```

Open:

- API docs: http://127.0.0.1:8010/docs
- Health: http://127.0.0.1:8010/health

Dashboard:

```powershell
python -m streamlit run src/hiring_agent/dashboard/app.py --server.address=127.0.0.1 --server.port=8510
```

Open:

- Dashboard: http://127.0.0.1:8510

## Docker

```powershell
docker compose up --build -d postgres api dashboard
docker compose exec api python scripts/seed_demo.py
```

Open:

- API docs: http://127.0.0.1:8010/docs
- Dashboard: http://127.0.0.1:8510

## MCP Server

Install optional AI/MCP dependencies:

```powershell
python -m pip install -e ".[ai,dev]"
```

Run MCP server:

```powershell
python -m hiring_agent.mcp_server.server
```

Exposed MCP tools:

- `search_jobs`
- `score_fit`
- `write_cover_letter`
- `get_hallucination_report`
- `run_hiring_pipeline`

MCP resource:

- `candidate://profile`

## API Endpoints

- `GET /health`
- `POST /jobs/ingest`
- `GET /jobs/search?q=rag`
- `POST /profile/chunks`
- `POST /scores`
- `GET /scores/{job_id}`
- `POST /cover-letter`
- `GET /hallucinations/{job_id}`
- `POST /pipeline/run`

## Tests

```powershell
python -m pytest
python -m ruff check .
python -m mypy src
```

## Resume Line

Built an AI Hiring Intelligence Agent using Python, FastAPI, RAG, vector search, LangGraph-style orchestration, MCP tools, guardrails, hallucination detection, self-consistency scoring, SQLAlchemy, Docker, pytest, and GitHub Actions CI to match job descriptions against candidate profiles and generate grounded, auditable cover letters.

