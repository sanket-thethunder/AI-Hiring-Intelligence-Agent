"""JSON parsing and repair guardrail."""

from __future__ import annotations

import json
import re
from typing import TypeVar

from pydantic import BaseModel, ValidationError

ModelT = TypeVar("ModelT", bound=BaseModel)


def extract_json_object(text: str) -> str:
    match = re.search(r"\{.*\}", text, flags=re.S)
    if not match:
        raise ValueError("No JSON object found in LLM output.")
    return match.group(0)


def parse_or_repair_json(text: str, model: type[ModelT]) -> ModelT:
    candidates = [text, extract_json_object(text)]
    last_error: Exception | None = None
    for candidate in candidates:
        try:
            return model.model_validate_json(candidate)
        except (ValidationError, json.JSONDecodeError, ValueError) as exc:
            last_error = exc
    raise ValueError(f"Could not parse structured output: {last_error}") from last_error

