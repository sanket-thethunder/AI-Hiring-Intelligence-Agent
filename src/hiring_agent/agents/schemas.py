"""Pydantic schemas shared by agents and API."""

from __future__ import annotations

from pydantic import BaseModel, Field


class ParsedJob(BaseModel):
    role: str
    seniority: str = "mid"
    must_have_skills: list[str] = Field(default_factory=list)
    nice_to_have_skills: list[str] = Field(default_factory=list)
    responsibilities: list[str] = Field(default_factory=list)


class JobInput(BaseModel):
    job_id: str
    title: str
    company: str = "Unknown"
    location: str = "Unknown"
    text: str
    source: str = "manual"


class ProfileChunkInput(BaseModel):
    section: str
    text: str


class RetrievedChunk(BaseModel):
    chunk_id: str
    section: str
    text: str
    similarity: float
    rerank_score: float


class FitScoreResult(BaseModel):
    job_id: str
    score: float
    confidence: str
    variance: float
    matching_skills: list[str]
    gaps: list[str]
    reasoning: str


class CoverLetterResult(BaseModel):
    job_id: str
    content: str
    hallucination_flag: bool
    hallucinated_claims: list[str] = Field(default_factory=list)
    retries: int = 0


class OrchestratorResult(BaseModel):
    run_id: str
    job_id: str
    score: FitScoreResult
    cover_letter: CoverLetterResult | None
    human_review_required: bool
    human_review_reason: str | None = None

