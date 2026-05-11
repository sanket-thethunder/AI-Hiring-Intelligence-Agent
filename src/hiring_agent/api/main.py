"""FastAPI app exposing the AI Hiring Intelligence Agent."""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from hiring_agent.agents.cover_letter import CoverLetterAgent
from hiring_agent.agents.fit_scoring import FitScoringAgent
from hiring_agent.agents.jd_ingestion import JDIngestionAgent
from hiring_agent.agents.profile_rag import ProfileRAGAgent
from hiring_agent.agents.schemas import JobInput
from hiring_agent.api.schemas import (
    CoverLetterRequest,
    HealthResponse,
    ProfileUpsertRequest,
    ProfileUpsertResponse,
    RunPipelineRequest,
    RunPipelineResponse,
    ScoreFitRequest,
    SearchJobsResponse,
)
from hiring_agent.db.session import get_db, init_db
from hiring_agent.orchestration.langgraph_orchestrator import OrchestratorAgent


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="AI Hiring Intelligence Agent",
    version="0.1.0",
    description="Multi-agent RAG hiring assistant with scoring, cover letters, guardrails, and MCP-ready tools.",
    lifespan=lifespan,
)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", service="ai-hiring-intelligence-agent")


@app.post("/jobs/ingest")
def ingest_job(payload: JobInput, db: Session = Depends(get_db)) -> dict:
    parsed = JDIngestionAgent(db).ingest(payload)
    return {"job_id": payload.job_id, "parsed": parsed.model_dump()}


@app.get("/jobs/search", response_model=SearchJobsResponse)
def search_jobs(q: str, limit: int = 5, db: Session = Depends(get_db)) -> SearchJobsResponse:
    return SearchJobsResponse(jobs=JDIngestionAgent(db).search_jobs(q, limit=limit))


@app.post("/profile/chunks", response_model=ProfileUpsertResponse)
def upsert_profile(payload: ProfileUpsertRequest, db: Session = Depends(get_db)) -> ProfileUpsertResponse:
    count = ProfileRAGAgent(db).upsert_profile_chunks(payload.chunks)
    return ProfileUpsertResponse(inserted_or_updated=count)


@app.post("/scores")
def score_fit(payload: ScoreFitRequest, db: Session = Depends(get_db)) -> dict:
    result = FitScoringAgent(db).score(payload.job_id, payload.job_text, payload.profile_context)
    return result.model_dump()


@app.get("/scores/{job_id}")
def get_score(job_id: str, db: Session = Depends(get_db)) -> dict:
    result = FitScoringAgent(db).latest_score(job_id)
    return result.model_dump() if result else {"job_id": job_id, "status": "not_found"}


@app.post("/cover-letter")
def write_cover_letter(payload: CoverLetterRequest, db: Session = Depends(get_db)) -> dict:
    result = CoverLetterAgent(db).write(payload.job_id, payload.role, payload.job_text, payload.profile_context)
    return result.model_dump()


@app.get("/hallucinations/{job_id}")
def hallucination_report(job_id: str, db: Session = Depends(get_db)) -> dict:
    return {"job_id": job_id, "findings": CoverLetterAgent(db).hallucination_report(job_id)}


@app.post("/pipeline/run", response_model=RunPipelineResponse)
def run_pipeline(payload: RunPipelineRequest, db: Session = Depends(get_db)) -> RunPipelineResponse:
    result = OrchestratorAgent(db).run(payload.job, payload.profile_chunks)
    return RunPipelineResponse.model_validate(result.model_dump())
