<div align="center">

<svg width="860" height="200" viewBox="0 0 860 200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0f0f13"/>
      <stop offset="100%" style="stop-color:#1a1a2e"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#ffffff"/>
      <stop offset="50%" style="stop-color:#a5b4fc"/>
      <stop offset="100%" style="stop-color:#2dd4bf"/>
    </linearGradient>
    <linearGradient id="lineGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#6366f1;stop-opacity:0"/>
      <stop offset="50%" style="stop-color:#6366f1;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#2dd4bf;stop-opacity:0"/>
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="3" result="coloredBlur"/>
      <feMerge><feMergeNode in="coloredBlur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="softglow">
      <feGaussianBlur stdDeviation="12" result="coloredBlur"/>
      <feMerge><feMergeNode in="coloredBlur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <radialGradient id="radPurple" cx="25%" cy="30%" r="50%">
      <stop offset="0%" style="stop-color:#6366f1;stop-opacity:0.25"/>
      <stop offset="100%" style="stop-color:#6366f1;stop-opacity:0"/>
    </radialGradient>
    <radialGradient id="radTeal" cx="80%" cy="70%" r="45%">
      <stop offset="0%" style="stop-color:#2dd4bf;stop-opacity:0.18"/>
      <stop offset="100%" style="stop-color:#2dd4bf;stop-opacity:0"/>
    </radialGradient>
    <!-- Grid pattern -->
    <pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse">
      <path d="M 30 0 L 0 0 0 30" fill="none" stroke="#6366f1" stroke-width="0.3" stroke-opacity="0.15"/>
    </pattern>
  </defs>

  <!-- Background -->
  <rect width="860" height="200" rx="16" fill="url(#bg)"/>
  <rect width="860" height="200" rx="16" fill="url(#grid)"/>
  <rect width="860" height="200" rx="16" fill="url(#radPurple)"/>
  <rect width="860" height="200" rx="16" fill="url(#radTeal)"/>

  <!-- Decorative circles -->
  <circle cx="760" cy="40" r="70" fill="none" stroke="#6366f1" stroke-width="0.5" stroke-opacity="0.2"/>
  <circle cx="760" cy="40" r="50" fill="none" stroke="#6366f1" stroke-width="0.5" stroke-opacity="0.15"/>
  <circle cx="100" cy="160" r="60" fill="none" stroke="#2dd4bf" stroke-width="0.5" stroke-opacity="0.15"/>

  <!-- Glowing dot accent -->
  <circle cx="52" cy="52" r="4" fill="#6366f1" filter="url(#glow)" opacity="0.9"/>
  <circle cx="808" cy="148" r="3" fill="#2dd4bf" filter="url(#glow)" opacity="0.9"/>

  <!-- Badge pill -->
  <rect x="40" y="30" width="170" height="22" rx="11" fill="#6366f1" fill-opacity="0.15" stroke="#6366f1" stroke-width="0.5" stroke-opacity="0.6"/>
  <text x="54" y="45" font-family="monospace" font-size="10" fill="#a5b4fc" letter-spacing="0.5">⬡  GenAI · Portfolio Project</text>

  <!-- Main Title -->
  <text x="40" y="100" font-family="Arial Black, sans-serif" font-size="38" font-weight="900" fill="url(#titleGrad)" filter="url(#softglow)">AI Hiring Intelligence Agent</text>

  <!-- Subtitle -->
  <text x="42" y="128" font-family="monospace" font-size="12" fill="#71717a" letter-spacing="0.5">Multi-Agent · RAG · Hallucination Detection · MCP Server · FastAPI</text>

  <!-- Divider line -->
  <line x1="40" y1="148" x2="820" y2="148" stroke="url(#lineGrad)" stroke-width="0.8"/>

  <!-- Stats row -->
  <text x="40" y="172" font-family="monospace" font-size="11" fill="#a5b4fc">🤖 5 Agents</text>
  <text x="140" y="172" font-family="monospace" font-size="11" fill="#2dd4bf">⚡ LangGraph</text>
  <text x="250" y="172" font-family="monospace" font-size="11" fill="#f472b6">🔍 pgvector RAG</text>
  <text x="380" y="172" font-family="monospace" font-size="11" fill="#fb923c">🛡️ Guardrails</text>
  <text x="490" y="172" font-family="monospace" font-size="11" fill="#4ade80">🔌 MCP Tools</text>
  <text x="590" y="172" font-family="monospace" font-size="11" fill="#a5b4fc">🐳 Docker</text>
  <text x="668" y="172" font-family="monospace" font-size="11" fill="#2dd4bf">✅ pytest + CI</text>
</svg>

</div>

---

## 🧠 Architecture

```mermaid
flowchart TD
    A["📥 JD Ingestion Agent\nHTML parse · structured output · embeddings"] --> B["🔍 Profile RAG Agent\nchunking · cosine search · re-ranking"]
    B --> C["📊 Fit Scoring Agent\nself-consistency · confidence bands · reasoning log"]
    C --> D{"Confidence OK?"}
    D -- yes --> E["✍️ Cover Letter Agent\ngrounded generation · retry logic"]
    E --> F{"Hallucination free?"}
    F -- yes --> G["✅ Final Output"]
    D -- no --> H["🧑‍💼 Human Review Queue"]
    F -- no --> H
    A --> I[("🗄️ PostgreSQL + pgvector")]
    B --> I
    C --> I
    E --> I
    I --> J["⚡ FastAPI + Streamlit"]
    I --> K["🔌 MCP Server Tools"]

    style A fill:#1e1b4b,stroke:#6366f1,color:#c7d2fe
    style B fill:#1e1b4b,stroke:#8b5cf6,color:#ddd6fe
    style C fill:#134e4a,stroke:#2dd4bf,color:#99f6e4
    style E fill:#4a044e,stroke:#f472b6,color:#fbcfe8
    style G fill:#14532d,stroke:#4ade80,color:#bbf7d0
    style H fill:#431407,stroke:#fb923c,color:#fed7aa
    style I fill:#0f172a,stroke:#6366f1,color:#a5b4fc
    style J fill:#0f172a,stroke:#2dd4bf,color:#99f6e4
    style K fill:#0f172a,stroke:#a5b4fc,color:#e0e7ff
```

---

## 🚀 What It Demonstrates

<div align="center">

<svg width="820" height="260" viewBox="0 0 820 260" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="cardBg1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1e1b4b;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#0f0f18;stop-opacity:1"/>
    </linearGradient>
    <linearGradient id="cardBg2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#134e4a;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#0f0f18;stop-opacity:1"/>
    </linearGradient>
    <linearGradient id="cardBg3" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#4a044e;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#0f0f18;stop-opacity:1"/>
    </linearGradient>
    <linearGradient id="cardBg4" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#431407;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#0f0f18;stop-opacity:1"/>
    </linearGradient>
    <linearGradient id="cardBg5" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#14532d;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#0f0f18;stop-opacity:1"/>
    </linearGradient>
    <linearGradient id="cardBg6" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#1e3a5f;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#0f0f18;stop-opacity:1"/>
    </linearGradient>
    <filter id="cardShadow">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000000" flood-opacity="0.5"/>
    </filter>
  </defs>

  <!-- Card 1: Multi-Agent -->
  <rect x="10" y="10" width="245" height="110" rx="10" fill="url(#cardBg1)" stroke="#6366f1" stroke-width="0.8" filter="url(#cardShadow)"/>
  <rect x="10" y="10" width="245" height="4" rx="2" fill="#6366f1"/>
  <text x="30" y="42" font-family="monospace" font-size="22">🕸️</text>
  <text x="62" y="38" font-family="Arial Black, sans-serif" font-size="12" font-weight="900" fill="#c7d2fe">Multi-Agent Orchestration</text>
  <text x="30" y="58" font-family="monospace" font-size="10" fill="#818cf8">LangGraph-style nodes &amp; state</text>
  <text x="30" y="72" font-family="monospace" font-size="10" fill="#818cf8">transitions with HITL escalation</text>
  <text x="30" y="95" font-family="monospace" font-size="9" fill="#4f46e5">orchestration/ · agents/</text>

  <!-- Card 2: RAG -->
  <rect x="287" y="10" width="245" height="110" rx="10" fill="url(#cardBg2)" stroke="#2dd4bf" stroke-width="0.8" filter="url(#cardShadow)"/>
  <rect x="287" y="10" width="245" height="4" rx="2" fill="#2dd4bf"/>
  <text x="307" y="42" font-family="monospace" font-size="22">🔍</text>
  <text x="339" y="38" font-family="Arial Black, sans-serif" font-size="12" font-weight="900" fill="#99f6e4">Profile RAG</text>
  <text x="307" y="58" font-family="monospace" font-size="10" fill="#5eead4">Chunking · vector retrieval</text>
  <text x="307" y="72" font-family="monospace" font-size="10" fill="#5eead4">cosine search · re-ranking</text>
  <text x="307" y="95" font-family="monospace" font-size="9" fill="#0d9488">agents/profile_rag.py</text>

  <!-- Card 3: Hallucination -->
  <rect x="564" y="10" width="245" height="110" rx="10" fill="url(#cardBg3)" stroke="#f472b6" stroke-width="0.8" filter="url(#cardShadow)"/>
  <rect x="564" y="10" width="245" height="4" rx="2" fill="#f472b6"/>
  <text x="584" y="42" font-family="monospace" font-size="22">🛡️</text>
  <text x="616" y="38" font-family="Arial Black, sans-serif" font-size="12" font-weight="900" fill="#fbcfe8">Hallucination Detection</text>
  <text x="584" y="58" font-family="monospace" font-size="10" fill="#f9a8d4">Grounded generation with</text>
  <text x="584" y="72" font-family="monospace" font-size="10" fill="#f9a8d4">retry logic + audit trail</text>
  <text x="584" y="95" font-family="monospace" font-size="9" fill="#be185d">agents/cover_letter.py</text>

  <!-- Card 4: Guardrails -->
  <rect x="10" y="140" width="245" height="110" rx="10" fill="url(#cardBg4)" stroke="#fb923c" stroke-width="0.8" filter="url(#cardShadow)"/>
  <rect x="10" y="140" width="245" height="4" rx="2" fill="#fb923c"/>
  <text x="30" y="172" font-family="monospace" font-size="22">⚔️</text>
  <text x="62" y="168" font-family="Arial Black, sans-serif" font-size="12" font-weight="900" fill="#fed7aa">Guardrails</text>
  <text x="30" y="188" font-family="monospace" font-size="10" fill="#fdba74">Prompt injection · JSON parse</text>
  <text x="30" y="202" font-family="monospace" font-size="10" fill="#fdba74">latency fallback · token overflow</text>
  <text x="30" y="225" font-family="monospace" font-size="9" fill="#c2410c">guardrails/</text>

  <!-- Card 5: Observability -->
  <rect x="287" y="140" width="245" height="110" rx="10" fill="url(#cardBg5)" stroke="#4ade80" stroke-width="0.8" filter="url(#cardShadow)"/>
  <rect x="287" y="140" width="245" height="4" rx="2" fill="#4ade80"/>
  <text x="307" y="172" font-family="monospace" font-size="22">🔭</text>
  <text x="339" y="168" font-family="Arial Black, sans-serif" font-size="12" font-weight="900" fill="#bbf7d0">Observability</text>
  <text x="307" y="188" font-family="monospace" font-size="10" fill="#86efac">Node traces · latency metrics</text>
  <text x="307" y="202" font-family="monospace" font-size="10" fill="#86efac">token estimates · Streamlit dash</text>
  <text x="307" y="225" font-family="monospace" font-size="9" fill="#15803d">dashboard/ · services/tracing.py</text>

  <!-- Card 6: MCP -->
  <rect x="564" y="140" width="245" height="110" rx="10" fill="url(#cardBg6)" stroke="#60a5fa" stroke-width="0.8" filter="url(#cardShadow)"/>
  <rect x="564" y="140" width="245" height="4" rx="2" fill="#60a5fa"/>
  <text x="584" y="172" font-family="monospace" font-size="22">🔌</text>
  <text x="616" y="168" font-family="Arial Black, sans-serif" font-size="12" font-weight="900" fill="#bfdbfe">MCP Server</text>
  <text x="584" y="188" font-family="monospace" font-size="10" fill="#93c5fd">5 tools exposed to external</text>
  <text x="584" y="202" font-family="monospace" font-size="10" fill="#93c5fd">AI clients + candidate resource</text>
  <text x="584" y="225" font-family="monospace" font-size="9" fill="#1d4ed8">mcp_server/</text>
</svg>

</div>

---

## 📁 Project Layout

```
src/hiring_agent/
├── agents/          # JD ingestion, profile RAG, fit scoring, cover letter
├── guardrails/      # LLM failure mode controls
├── orchestration/   # LangGraph-style orchestrator and HITL escalation
├── mcp_server/      # MCP tools and candidate profile resource
├── api/             # FastAPI app
├── dashboard/       # Streamlit observability dashboard
├── db/              # SQLAlchemy schema and sessions
└── services/        # embeddings, LLM abstraction, tracing
tests/
├── unit/            # mocked/offline agent and guardrail tests
├── integration/     # end-to-end orchestration tests
└── eval/            # lightweight LLM quality checks
```

---

## ⚡ API Endpoints

<div align="center">

<svg width="700" height="130" viewBox="0 0 700 130" xmlns="http://www.w3.org/2000/svg">
  <rect width="700" height="130" rx="12" fill="#0f0f13"/>
  <!-- GET pills -->
  <rect x="10" y="12" width="135" height="26" rx="6" fill="#0d2a2a" stroke="#2dd4bf" stroke-width="0.6"/>
  <text x="18" y="29" font-family="monospace" font-size="10" fill="#2dd4bf" font-weight="bold">GET</text>
  <text x="50" y="29" font-family="monospace" font-size="10" fill="#99f6e4">/health</text>

  <rect x="157" y="12" width="190" height="26" rx="6" fill="#2a1a0d" stroke="#fb923c" stroke-width="0.6"/>
  <text x="165" y="29" font-family="monospace" font-size="10" fill="#fb923c" font-weight="bold">POST</text>
  <text x="203" y="29" font-family="monospace" font-size="10" fill="#fed7aa">/jobs/ingest</text>

  <rect x="359" y="12" width="215" height="26" rx="6" fill="#0d2a2a" stroke="#2dd4bf" stroke-width="0.6"/>
  <text x="367" y="29" font-family="monospace" font-size="10" fill="#2dd4bf" font-weight="bold">GET</text>
  <text x="399" y="29" font-family="monospace" font-size="10" fill="#99f6e4">/jobs/search?q=rag</text>

  <rect x="10" y="50" width="225" height="26" rx="6" fill="#2a1a0d" stroke="#fb923c" stroke-width="0.6"/>
  <text x="18" y="67" font-family="monospace" font-size="10" fill="#fb923c" font-weight="bold">POST</text>
  <text x="56" y="67" font-family="monospace" font-size="10" fill="#fed7aa">/profile/chunks</text>

  <rect x="247" y="50" width="130" height="26" rx="6" fill="#2a1a0d" stroke="#fb923c" stroke-width="0.6"/>
  <text x="255" y="67" font-family="monospace" font-size="10" fill="#fb923c" font-weight="bold">POST</text>
  <text x="293" y="67" font-family="monospace" font-size="10" fill="#fed7aa">/scores</text>

  <rect x="389" y="50" width="210" height="26" rx="6" fill="#0d2a2a" stroke="#2dd4bf" stroke-width="0.6"/>
  <text x="397" y="67" font-family="monospace" font-size="10" fill="#2dd4bf" font-weight="bold">GET</text>
  <text x="429" y="67" font-family="monospace" font-size="10" fill="#99f6e4">/scores/{job_id}</text>

  <rect x="10" y="90" width="200" height="26" rx="6" fill="#2a1a0d" stroke="#fb923c" stroke-width="0.6"/>
  <text x="18" y="107" font-family="monospace" font-size="10" fill="#fb923c" font-weight="bold">POST</text>
  <text x="56" y="107" font-family="monospace" font-size="10" fill="#fed7aa">/cover-letter</text>

  <rect x="222" y="90" width="265" height="26" rx="6" fill="#0d2a2a" stroke="#2dd4bf" stroke-width="0.6"/>
  <text x="230" y="107" font-family="monospace" font-size="10" fill="#2dd4bf" font-weight="bold">GET</text>
  <text x="262" y="107" font-family="monospace" font-size="10" fill="#99f6e4">/hallucinations/{job_id}</text>

  <rect x="499" y="90" width="190" height="26" rx="6" fill="#2a1a0d" stroke="#fb923c" stroke-width="0.6"/>
  <text x="507" y="107" font-family="monospace" font-size="10" fill="#fb923c" font-weight="bold">POST</text>
  <text x="545" y="107" font-family="monospace" font-size="10" fill="#fed7aa">/pipeline/run</text>
</svg>

</div>

---

## 🔌 MCP Tools

| Tool | Description |
|------|-------------|
| `search_jobs` | Search ingested job descriptions |
| `score_fit` | Score candidate–JD fit with reasoning |
| `write_cover_letter` | Generate a grounded cover letter |
| `get_hallucination_report` | Fetch hallucination audit for a job |
| `run_hiring_pipeline` | Run the full end-to-end pipeline |

**Resource:** `candidate://profile`

---

## 🛠️ Run Locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python scripts/seed_demo.py
python -m uvicorn hiring_agent.api.main:app --reload --host 127.0.0.1 --port 8010
```

| Service | URL |
|---------|-----|
| 📖 API Docs | http://127.0.0.1:8010/docs |
| 💚 Health | http://127.0.0.1:8010/health |
| 📊 Dashboard | http://127.0.0.1:8510 |

### Docker

```powershell
docker compose up --build -d postgres api dashboard
docker compose exec api python scripts/seed_demo.py
```

---

## 🧪 Tests & Quality

```powershell
python -m pytest          # full test suite
python -m ruff check .    # linting
python -m mypy src        # type checking
```

---


## 🏗️ Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

</div>
