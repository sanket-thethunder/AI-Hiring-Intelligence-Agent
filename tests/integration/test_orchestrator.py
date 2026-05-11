from sqlalchemy.orm import sessionmaker

from hiring_agent.agents.schemas import JobInput, ProfileChunkInput
from hiring_agent.db.models import AgentTrace, Base
from hiring_agent.db.session import make_engine
from hiring_agent.orchestration.langgraph_orchestrator import OrchestratorAgent


def test_orchestrator_runs_full_pipeline_and_logs_traces():
    engine = make_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    session = sessionmaker(bind=engine, future=True)()
    job = JobInput(
        job_id="job-full",
        title="AI Engineer",
        text="Python FastAPI LangGraph RAG MCP Docker pytest guardrails observability",
    )
    profile = [
        ProfileChunkInput(section="skills", text="Python FastAPI RAG MCP Docker pytest observability"),
        ProfileChunkInput(section="projects", text="Built LangGraph-style orchestration and guardrail tests."),
    ]

    result = OrchestratorAgent(session).run(job, profile)

    assert result.score.score >= 80
    assert result.cover_letter is not None
    assert session.query(AgentTrace).count() >= 5

