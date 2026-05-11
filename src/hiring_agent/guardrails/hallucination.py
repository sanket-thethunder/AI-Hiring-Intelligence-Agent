"""Hallucination detection helpers."""

from __future__ import annotations

from dataclasses import dataclass

from hiring_agent.services.embeddings import tokenize


@dataclass
class HallucinationFinding:
    claim: str
    severity: str = "medium"


def detect_unsupported_claims(output: str, source_context: str) -> list[HallucinationFinding]:
    findings: list[HallucinationFinding] = []
    source_tokens = set(tokenize(source_context))
    output_lower = output.lower()
    sensitive_claims = {
        "aws": "AWS",
        "kubernetes": "Kubernetes",
        "certified": "certified",
        "managed team": "managed team",
        "phd": "PhD",
    }
    for token, label in sensitive_claims.items():
        if token in output_lower and token not in source_tokens and token.replace(" ", "") not in source_tokens:
            findings.append(HallucinationFinding(claim=label, severity="high"))
    return findings

