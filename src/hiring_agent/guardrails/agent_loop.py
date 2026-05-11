"""Agent loop max-iteration guardrail."""

from __future__ import annotations


class MaxIterationsExceeded(RuntimeError):
    pass


def enforce_max_iterations(iteration: int, max_iterations: int) -> None:
    if iteration > max_iterations:
        raise MaxIterationsExceeded(f"Agent exceeded max_iterations={max_iterations}")

