"""FastAPI schemas."""

from __future__ import annotations

from pydantic import BaseModel, Field

from hiring_agent.agents.schemas import JobInput, OrchestratorResult, ProfileChunkInput


class HealthResponse(BaseModel):
    status: str
    service: str


class SearchJobsResponse(BaseModel):
    jobs: list[dict]


class ProfileUpsertRequest(BaseModel):
    chunks: list[ProfileChunkInput]


class ProfileUpsertResponse(BaseModel):
    inserted_or_updated: int


class ScoreFitRequest(BaseModel):
    job_id: str
    job_text: str = Field(min_length=20)
    profile_context: str = Field(min_length=20)


class CoverLetterRequest(BaseModel):
    job_id: str
    role: str
    job_text: str = Field(min_length=20)
    profile_context: str = Field(min_length=20)


class RunPipelineRequest(BaseModel):
    job: JobInput
    profile_chunks: list[ProfileChunkInput] | None = None


class RunPipelineResponse(OrchestratorResult):
    pass

