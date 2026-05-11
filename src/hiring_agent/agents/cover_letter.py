"""Cover Letter Agent with grounding, hallucination detection, and retry logic."""

from __future__ import annotations

import json

from sqlalchemy.orm import Session

from hiring_agent.agents.schemas import CoverLetterResult
from hiring_agent.config import get_settings
from hiring_agent.db.models import CoverLetter, HallucinationLog
from hiring_agent.guardrails.agent_loop import enforce_max_iterations
from hiring_agent.guardrails.hallucination import detect_unsupported_claims
from hiring_agent.services.llm import HiringLLM


class CoverLetterAgent:
    """Writes grounded cover letters and validates unsupported claims."""

    def __init__(self, session: Session, llm: HiringLLM | None = None) -> None:
        self.session = session
        self.llm = llm or HiringLLM()
        self.settings = get_settings()

    def write(self, job_id: str, role: str, job_text: str, profile_context: str) -> CoverLetterResult:
        hallucinated_claims: list[str] = []
        content = ""
        for attempt in range(self.settings.max_cover_letter_retries + 1):
            enforce_max_iterations(attempt + 1, self.settings.max_cover_letter_retries + 1)
            strictness = "Use only the provided context. Do not invent any employer, metric, certification, or tool."
            content = self.llm.complete(
                "Write a grounded cover letter.",
                f"{strictness}\nROLE: {role}\nJOB:\n{job_text}\n\nSOURCE_CONTEXT:\n- {profile_context}",
            ).text
            findings = detect_unsupported_claims(content, profile_context)
            verifier = self.llm.complete(
                "Hallucination detector. Return JSON with has_hallucination and claims.",
                f"SOURCE_CONTEXT:{profile_context}\nCOVER_LETTER:{content}",
                json_mode=True,
            )
            detected = json.loads(verifier.text)
            hallucinated_claims = sorted({item.claim for item in findings} | set(detected.get("claims", [])))
            if not hallucinated_claims:
                break

        hallucination_flag = bool(hallucinated_claims)
        letter = CoverLetter(
            job_id=job_id,
            content=content,
            hallucination_flag=hallucination_flag,
        )
        self.session.add(letter)
        for claim in hallucinated_claims:
            self.session.add(HallucinationLog(job_id=job_id, claim=claim, severity="high"))
        self.session.commit()
        return CoverLetterResult(
            job_id=job_id,
            content=content,
            hallucination_flag=hallucination_flag,
            hallucinated_claims=hallucinated_claims,
            retries=min(self.settings.max_cover_letter_retries, len(hallucinated_claims)),
        )

    def hallucination_report(self, job_id: str) -> list[dict]:
        rows = (
            self.session.query(HallucinationLog)
            .filter(HallucinationLog.job_id == job_id)
            .order_by(HallucinationLog.created_at.desc())
            .all()
        )
        return [
            {"claim": row.claim, "severity": row.severity, "created_at": row.created_at.isoformat()}
            for row in rows
        ]
