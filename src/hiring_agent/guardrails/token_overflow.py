"""Context length validation guardrail."""

from __future__ import annotations


def trim_context(chunks: list[str], max_chars: int) -> str:
    selected: list[str] = []
    used = 0
    for chunk in chunks:
        separator_cost = 1 if selected else 0
        if used + separator_cost + len(chunk) > max_chars:
            break
        selected.append(chunk)
        used += separator_cost + len(chunk)
    return "\n".join(selected)
