"""JD Ingestion Agent: fetch, parse, embed, and store job descriptions."""

from __future__ import annotations

import json

import httpx
from bs4 import BeautifulSoup
from sqlalchemy.orm import Session

from hiring_agent.agents.schemas import JobInput, ParsedJob
from hiring_agent.db.models import JobDescription
from hiring_agent.guardrails.json_repair import parse_or_repair_json
from hiring_agent.guardrails.prompt_injection import sanitize_input
from hiring_agent.services.embeddings import LocalEmbeddingService, serialize_embedding
from hiring_agent.services.llm import HiringLLM


class JDIngestionAgent:
    """Scrapes/parses job descriptions and stores embeddings."""

    def __init__(self, session: Session, llm: HiringLLM | None = None) -> None:
        self.session = session
        self.llm = llm or HiringLLM()
        self.embeddings = LocalEmbeddingService()

    async def fetch_html(self, url: str) -> str:
        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get(url)
            response.raise_for_status()
            return response.text

    @staticmethod
    def parse_html(html: str) -> str:
        soup = BeautifulSoup(html, "html.parser")
        for tag in soup(["script", "style", "noscript"]):
            tag.extract()
        return " ".join(soup.get_text(" ").split())

    def extract_structured_fields(self, text: str) -> ParsedJob:
        safe_text = sanitize_input(text)
        response = self.llm.complete(
            (
                "Extract job fields as JSON. Return role, seniority, must_have_skills, "
                "nice_to_have_skills, responsibilities."
            ),
            safe_text,
            json_mode=True,
        )
        return parse_or_repair_json(response.text, ParsedJob)

    def ingest(self, job: JobInput) -> ParsedJob:
        safe_text = sanitize_input(job.text)
        parsed = self.extract_structured_fields(safe_text)
        embedding = self.embeddings.embed(safe_text)
        self.session.merge(
            JobDescription(
                job_id=job.job_id,
                source=job.source,
                title=job.title,
                company=job.company,
                location=job.location,
                raw_text=safe_text,
                structured_json=parsed.model_dump_json(),
                embedding=serialize_embedding(embedding),
            )
        )
        self.session.commit()
        return parsed

    def search_jobs(self, query: str, limit: int = 5) -> list[dict]:
        query_embedding = self.embeddings.embed(query)
        jobs = self.session.query(JobDescription).all()
        from hiring_agent.services.embeddings import cosine_similarity, deserialize_embedding

        ranked = sorted(
            jobs,
            key=lambda item: cosine_similarity(query_embedding, deserialize_embedding(item.embedding)),
            reverse=True,
        )
        return [
            {
                "job_id": job.job_id,
                "title": job.title,
                "company": job.company,
                "location": job.location,
                "structured": json.loads(job.structured_json),
            }
            for job in ranked[:limit]
        ]
