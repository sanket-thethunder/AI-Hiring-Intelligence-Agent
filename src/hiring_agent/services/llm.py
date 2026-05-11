"""LLM abstraction with offline deterministic behavior for tests."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass

from hiring_agent.services.embeddings import tokenize


@dataclass
class LLMResult:
    text: str
    provider: str = "offline"


class HiringLLM:
    """Prompt interface used by all agents.

    The offline mode is intentionally deterministic so pytest and CI never require paid API calls.
    Real providers can be added behind this interface without changing agent code.
    """

    def complete(self, system: str, prompt: str, *, json_mode: bool = False) -> LLMResult:
        lower_system = system.lower()
        if "extract job fields" in lower_system:
            return LLMResult(text=json.dumps(self._extract_job_json(prompt)))
        if "score candidate fit" in lower_system:
            return LLMResult(text=json.dumps(self._score_fit_json(prompt)))
        if "cover letter" in lower_system:
            return LLMResult(text=self._cover_letter(prompt))
        if "hallucination" in lower_system:
            return LLMResult(text=json.dumps(self._detect_hallucinations(prompt)))
        return LLMResult(text="Offline LLM response generated from deterministic rules.")

    @staticmethod
    def _extract_job_json(text: str) -> dict:
        skills = sorted(
            {
                token
                for token in tokenize(text)
                if token
                in {
                    "python",
                    "fastapi",
                    "langgraph",
                    "langchain",
                    "rag",
                    "mcp",
                    "pgvector",
                    "postgresql",
                    "docker",
                    "pytest",
                    "guardrails",
                    "observability",
                    "agents",
                    "embeddings",
                }
            }
        )
        title_match = re.search(r"(ai engineer|ml engineer|genai engineer|data scientist|python developer)", text, re.I)
        seniority = "senior" if re.search(r"senior|lead|5\+|6\+", text, re.I) else "mid"
        return {
            "role": title_match.group(1).title() if title_match else "AI Engineer",
            "seniority": seniority,
            "must_have_skills": skills,
            "nice_to_have_skills": [],
            "responsibilities": ["Build agentic AI systems", "Implement RAG and evaluation workflows"],
        }

    @staticmethod
    def _score_fit_json(prompt: str) -> dict:
        jd_part, _, profile_part = prompt.partition("PROFILE_CONTEXT:")
        jd_tokens = set(tokenize(jd_part))
        profile_tokens = set(tokenize(profile_part))
        core = {"python", "fastapi", "rag", "langgraph", "mcp", "docker", "pytest", "postgresql", "pgvector"}
        matching = sorted(core & jd_tokens & profile_tokens)
        gaps = sorted((core & jd_tokens) - profile_tokens)
        score = min(100, 35 + len(matching) * 9 - len(gaps) * 5)
        return {
            "score": max(0, score),
            "matching_skills": matching,
            "gaps": gaps,
            "reasoning": (
                "Score is based on overlap between required JD skills and grounded candidate context. "
                f"Matched {len(matching)} core skills and found {len(gaps)} gaps."
            ),
        }

    @staticmethod
    def _cover_letter(prompt: str) -> str:
        jd_title = "AI Engineer"
        match = re.search(r"ROLE:\s*(.+)", prompt)
        if match:
            jd_title = match.group(1).strip()
        context_lines = [
            line.strip("- ").strip()
            for line in prompt.splitlines()
            if line.strip().startswith("-") and len(line.strip()) > 8
        ]
        evidence = " ".join(context_lines[:3]) or "my Python, RAG, API, and AI engineering experience"
        return (
            f"Dear Hiring Team,\n\nI am excited to apply for the {jd_title} role. "
            f"My background aligns with this position through {evidence}. "
            "I focus on building reliable AI systems with retrieval, evaluation, guardrails, APIs, tests, "
            "and clear observability so outputs are useful and auditable.\n\n"
            "Thank you for your consideration."
        )

    @staticmethod
    def _detect_hallucinations(prompt: str) -> dict:
        context_match = re.search(r"SOURCE_CONTEXT:(.*)COVER_LETTER:", prompt, re.S)
        letter_match = re.search(r"COVER_LETTER:(.*)", prompt, re.S)
        context = context_match.group(1).lower() if context_match else ""
        letter = letter_match.group(1) if letter_match else prompt
        risky_claims = []
        claim_patterns = [
            r"\b\d+\+?\s+years\b",
            r"\bcertified\b",
            r"\baws\b",
            r"\bkubernetes\b",
            r"\bmanaged a team\b",
        ]
        for pattern in claim_patterns:
            for match in re.findall(pattern, letter, flags=re.I):
                if match.lower() not in context:
                    risky_claims.append(match)
        return {"has_hallucination": bool(risky_claims), "claims": risky_claims}
