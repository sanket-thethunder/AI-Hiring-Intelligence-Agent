"""Self-consistency and non-determinism controls."""

from __future__ import annotations

import statistics


def average_scores(scores: list[float]) -> tuple[float, float, str]:
    if not scores:
        return 0.0, 0.0, "low"
    mean = statistics.fmean(scores)
    variance = max(scores) - min(scores) if len(scores) > 1 else 0.0
    confidence = "low" if variance > 15 else "high"
    return float(mean), float(variance), confidence

