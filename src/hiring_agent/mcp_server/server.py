"""MCP server exposing hiring intelligence tools.

Run with:
    python -m hiring_agent.mcp_server.server

If the official `mcp` package is unavailable, this module still imports and explains what to install.
"""

from __future__ import annotations

from typing import Any

from hiring_agent.agents.cover_letter import CoverLetterAgent
from hiring_agent.agents.fit_scoring import FitScoringAgent
from hiring_agent.agents.jd_ingestion import JDIngestionAgent
from hiring_agent.agents.schemas import JobInput, ProfileChunkInput
from hiring_agent.db.session import SessionLocal, init_db
from hiring_agent.orchestration.langgraph_orchestrator import OrchestratorAgent

FastMCP: Any = None
try:
    from mcp.server.fastmcp import FastMCP as _FastMCP

    FastMCP = _FastMCP
except Exception:  # pragma: no cover - exercised only when optional dependency is missing
    pass


if FastMCP is not None:
    mcp = FastMCP("ai-hiring-intelligence-agent")

    @mcp.resource("candidate://profile")
    def candidate_profile() -> str:
        return (
            "Candidate profile chunks include Python, FastAPI, RAG, LangGraph-style orchestration, "
            "MCP server design, guardrails, testing, Docker, and observability projects."
        )

    @mcp.tool()
    def search_jobs(query: str, limit: int = 5) -> list[dict]:
        init_db()
        with SessionLocal() as session:
            return JDIngestionAgent(session).search_jobs(query, limit=limit)

    @mcp.tool()
    def score_fit(job_id: str, job_text: str, profile_context: str) -> dict:
        init_db()
        with SessionLocal() as session:
            return FitScoringAgent(session).score(job_id, job_text, profile_context).model_dump()

    @mcp.tool()
    def write_cover_letter(job_id: str, role: str, job_text: str, profile_context: str) -> dict:
        init_db()
        with SessionLocal() as session:
            return CoverLetterAgent(session).write(job_id, role, job_text, profile_context).model_dump()

    @mcp.tool()
    def get_hallucination_report(job_id: str) -> list[dict]:
        init_db()
        with SessionLocal() as session:
            return CoverLetterAgent(session).hallucination_report(job_id)

    @mcp.tool()
    def run_hiring_pipeline(job_id: str, title: str, company: str, job_text: str) -> dict:
        init_db()
        with SessionLocal() as session:
            job = JobInput(job_id=job_id, title=title, company=company, text=job_text)
            profile = [
                ProfileChunkInput(section="skills", text=candidate_profile()),
            ]
            return OrchestratorAgent(session).run(job, profile).model_dump()


def main() -> None:
    if FastMCP is None:
        raise RuntimeError("Install optional MCP dependency first: python -m pip install '.[ai]'")
    mcp.run()


if __name__ == "__main__":
    main()
