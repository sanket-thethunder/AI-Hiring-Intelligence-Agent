"""Fit Scoring Agent: self-consistency scoring with reasoning and confidence."""

from __future__ import annotations

import json

from sqlalchemy.orm import Session

from hiring_agent.agents.schemas import FitScoreResult
from hiring_agent.config import get_settings
from hiring_agent.db.models import FitScore
from hiring_agent.guardrails.json_repair import extract_json_object
from hiring_agent.guardrails.non_determinism import average_scores
from hiring_agent.services.llm import HiringLLM


class FitScoringAgent:
    """Scores candidate fit against a JD using repeated LLM scoring passes."""

    def __init__(self, session: Session, llm: HiringLLM | None = None) -> None:
        self.session = session
        self.llm = llm or HiringLLM()
        self.settings = get_settings()

    def score(self, job_id: str, job_text: str, profile_context: str) -> FitScoreResult:
        raw_runs: list[dict] = []
        for _ in range(self.settings.score_runs):
            response = self.llm.complete(
                "Score candidate fit as JSON with score, matching_skills, gaps, reasoning.",
                f"JOB_DESCRIPTION:\n{job_text}\n\nPROFILE_CONTEXT:\n{profile_context}",
                json_mode=True,
            )
            raw_runs.append(json.loads(extract_json_object(response.text)))

        scores = [float(run["score"]) for run in raw_runs]
        mean_score, variance, confidence = average_scores(scores)
        matching_skills = sorted({skill for run in raw_runs for skill in run.get("matching_skills", [])})
        gaps = sorted({gap for run in raw_runs for gap in run.get("gaps", [])})
        reasoning = "\n".join(run.get("reasoning", "") for run in raw_runs)
        result = FitScoreResult(
            job_id=job_id,
            score=round(mean_score, 2),
            confidence=confidence,
            variance=round(variance, 2),
            matching_skills=matching_skills,
            gaps=gaps,
            reasoning=reasoning,
        )
        self.session.add(
            FitScore(
                job_id=job_id,
                score=result.score,
                confidence=result.confidence,
                variance=result.variance,
                matching_skills=json.dumps(result.matching_skills),
                gaps=json.dumps(result.gaps),
                reasoning=result.reasoning,
            )
        )
        self.session.commit()
        return result

    def latest_score(self, job_id: str) -> FitScoreResult | None:
        score = (
            self.session.query(FitScore)
            .filter(FitScore.job_id == job_id)
            .order_by(FitScore.created_at.desc())
            .first()
        )
        if score is None:
            return None
        return FitScoreResult(
            job_id=score.job_id,
            score=score.score,
            confidence=score.confidence,
            variance=score.variance,
            matching_skills=json.loads(score.matching_skills),
            gaps=json.loads(score.gaps),
            reasoning=score.reasoning,
        )

