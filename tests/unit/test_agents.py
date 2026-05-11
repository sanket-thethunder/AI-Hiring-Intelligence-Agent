from sqlalchemy.orm import sessionmaker

from hiring_agent.agents.cover_letter import CoverLetterAgent
from hiring_agent.agents.fit_scoring import FitScoringAgent
from hiring_agent.agents.jd_ingestion import JDIngestionAgent
from hiring_agent.agents.profile_rag import ProfileRAGAgent
from hiring_agent.agents.schemas import JobInput, ProfileChunkInput
from hiring_agent.db.models import Base
from hiring_agent.db.session import make_engine


def session_factory():
    engine = make_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    return sessionmaker(bind=engine, future=True)()


def test_jd_ingestion_parses_and_searches_job():
    session = session_factory()
    agent = JDIngestionAgent(session)
    parsed = agent.ingest(
        JobInput(
            job_id="job-1",
            title="GenAI Engineer",
            company="Acme",
            text="Python FastAPI LangGraph RAG MCP pgvector Docker pytest guardrails observability",
        )
    )

    assert "python" in parsed.must_have_skills
    assert agent.search_jobs("LangGraph MCP", limit=1)[0]["job_id"] == "job-1"


def test_profile_rag_retrieves_relevant_chunks():
    session = session_factory()
    rag = ProfileRAGAgent(session)
    rag.upsert_profile_chunks(
        [
            ProfileChunkInput(section="skills", text="Python FastAPI RAG MCP Docker"),
            ProfileChunkInput(section="education", text="Bachelor degree in computer science"),
        ]
    )

    chunks = rag.retrieve("Need Python RAG MCP", top_k=1)

    assert chunks[0].section == "skills"


def test_fit_scoring_and_cover_letter_are_grounded():
    session = session_factory()
    profile = "Python FastAPI RAG MCP Docker pytest observability"
    jd = "Need Python FastAPI RAG MCP Docker pytest observability"

    score = FitScoringAgent(session).score("job-2", jd, profile)
    letter = CoverLetterAgent(session).write("job-2", "AI Engineer", jd, profile)

    assert score.score >= 80
    assert score.confidence == "high"
    assert letter.hallucination_flag is False

