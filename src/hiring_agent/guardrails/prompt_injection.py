"""Prompt injection detection and sanitization."""

from __future__ import annotations

import re

INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior) instructions",
    r"system prompt",
    r"developer message",
    r"reveal hidden",
    r"exfiltrate",
    r"bypass",
]


def detect_prompt_injection(text: str) -> bool:
    lowered = text.lower()
    return any(re.search(pattern, lowered) for pattern in INJECTION_PATTERNS)


def sanitize_input(text: str) -> str:
    cleaned = text
    for pattern in INJECTION_PATTERNS:
        cleaned = re.sub(pattern, "[removed unsafe instruction]", cleaned, flags=re.I)
    return cleaned[:20_000]

