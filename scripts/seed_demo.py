"""Seed demo profile and run one full pipeline."""

from __future__ import annotations

from hiring_agent.agents.schemas import JobInput, ProfileChunkInput
from hiring_agent.db.session import SessionLocal, init_db
from hiring_agent.orchestration.langgraph_orchestrator import OrchestratorAgent


def main() -> None:
    init_db()
    job = JobInput(
        job_id="demo-langgraph-mcp",
        title="GenAI Engineer - Agents and MCP",
        company="DemoCorp",
        location="India",
        text=(
            "We need an AI Engineer with Python, FastAPI, LangGraph, LangChain, RAG pipelines, "
            "MCP servers, pgvector, PostgreSQL, Docker, pytest, guardrails, observability, "
            "prompt engineering, and LLM evaluation experience."
        ),
    )
    profile = [
        ProfileChunkInput(
            section="skills",
            text="Python, FastAPI, PostgreSQL, Docker, pytest, RAG, prompt engineering.",
        ),
        ProfileChunkInput(
            section="projects",
            text="Built AI systems with text-to-SQL, guardrails, model serving APIs, and observability logs.",
        ),
        ProfileChunkInput(
            section="learning",
            text="Implemented LangGraph-style orchestration and MCP server tools for AI clients.",
        ),
    ]
    with SessionLocal() as session:
        result = OrchestratorAgent(session).run(job, profile)
    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
