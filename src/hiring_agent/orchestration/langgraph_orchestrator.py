"""LangGraph-style orchestrator for the multi-agent hiring pipeline."""

from __future__ import annotations

import json
import time
import uuid

from sqlalchemy.orm import Session

from hiring_agent.agents.cover_letter import CoverLetterAgent
from hiring_agent.agents.fit_scoring import FitScoringAgent
from hiring_agent.agents.jd_ingestion import JDIngestionAgent
from hiring_agent.agents.profile_rag import ProfileRAGAgent
from hiring_agent.agents.schemas import JobInput, OrchestratorResult, ProfileChunkInput
from hiring_agent.db.models import HumanReviewItem
from hiring_agent.services.tracing import TraceCollector

DEFAULT_PROFILE = [
    ProfileChunkInput(
        section="skills",
        text="Python, FastAPI, SQLAlchemy, PostgreSQL, Docker, pytest, Streamlit, MLflow, prompt engineering.",
    ),
    ProfileChunkInput(
        section="projects",
        text=(
            "Built RAG-style AI analyst, model serving APIs, structured logging, "
            "test suites, and Docker Compose stacks."
        ),
    ),
    ProfileChunkInput(
        section="experience",
        text=(
            "Implemented ETL pipelines, ML fraud and churn models, AI explanations, "
            "guardrails, and observability logs."
        ),
    ),
]


class OrchestratorAgent:
    """Routes JD ingestion, retrieval, scoring, writing, validation, and review escalation."""

    def __init__(self, session: Session) -> None:
        self.session = session
        self.ingestion = JDIngestionAgent(session)
        self.rag = ProfileRAGAgent(session)
        self.scoring = FitScoringAgent(session)
        self.cover_letters = CoverLetterAgent(session)

    def run(self, job: JobInput, profile_chunks: list[ProfileChunkInput] | None = None) -> OrchestratorResult:
        run_id = str(uuid.uuid4())
        trace = TraceCollector(run_id=run_id, session=self.session)

        parsed = self._trace(trace, "ingest", job.model_dump(), lambda: self.ingestion.ingest(job))
        self._trace(
            trace,
            "profile_upsert",
            {"chunks": len(profile_chunks or DEFAULT_PROFILE)},
            lambda: self.rag.upsert_profile_chunks(profile_chunks or DEFAULT_PROFILE),
        )
        retrieved = self._trace(trace, "retrieve", {"job_id": job.job_id}, lambda: self.rag.retrieve(job.text, top_k=5))
        context = self.rag.build_context(retrieved)
        score = self._trace(
            trace,
            "score",
            {"job_id": job.job_id, "chunks": [chunk.model_dump() for chunk in retrieved]},
            lambda: self.scoring.score(job.job_id, job.text, context),
        )

        human_review_required = False
        human_review_reason = None
        cover_letter = None
        if score.score < 40 or score.confidence == "low":
            human_review_required = True
            human_review_reason = "Low fit score or low confidence scoring variance."
        else:
            cover_letter = self._trace(
                trace,
                "write_and_validate",
                {"job_id": job.job_id, "role": parsed.role},
                lambda: self.cover_letters.write(job.job_id, parsed.role, job.text, context),
            )
            if cover_letter.hallucination_flag:
                human_review_required = True
                human_review_reason = "Cover letter still contains unsupported claims after retries."

        if human_review_required:
            self.session.add(
                HumanReviewItem(
                    run_id=run_id,
                    job_id=job.job_id,
                    reason=human_review_reason or "Review required",
                )
            )
            self.session.commit()

        result = OrchestratorResult(
            run_id=run_id,
            job_id=job.job_id,
            score=score,
            cover_letter=cover_letter,
            human_review_required=human_review_required,
            human_review_reason=human_review_reason,
        )
        trace.log("final", {"job_id": job.job_id}, result.model_dump())
        return result

    def _trace(self, trace: TraceCollector, node_name: str, input_payload: dict, fn):
        started = time.perf_counter()
        output = fn()
        latency_ms = (time.perf_counter() - started) * 1000
        if hasattr(output, "model_dump"):
            output_payload = output.model_dump()
        elif isinstance(output, list):
            output_payload = [item.model_dump() if hasattr(item, "model_dump") else item for item in output]
        else:
            output_payload = output
        trace.log(node_name, input_payload, json.loads(json.dumps(output_payload, default=str)), latency_ms)
        return output
