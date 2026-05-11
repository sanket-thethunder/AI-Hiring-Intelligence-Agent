"""Latency timeout and cache fallback guardrail."""

from __future__ import annotations

import time
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


def run_with_timeout_fallback(fn: Callable[[], T], fallback: T, timeout_seconds: float) -> T:
    started = time.perf_counter()
    result = fn()
    if time.perf_counter() - started > timeout_seconds:
        return fallback
    return result

