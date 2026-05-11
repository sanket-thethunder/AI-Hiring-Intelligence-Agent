"""Trace logging for agent observability."""

from __future__ import annotations

import json
import time
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any

from sqlalchemy.orm import Session

from hiring_agent.db.models import AgentTrace


def estimate_tokens(payload: Any) -> int:
    return max(1, len(json.dumps(payload, default=str)) // 4)


@dataclass
class TraceCollector:
    run_id: str
    session: Session | None = None
    records: list[dict] = field(default_factory=list)

    @contextmanager
    def node(self, name: str, input_payload: Any):
        started = time.perf_counter()
        output_payload: Any = {}
        try:
            yield lambda output: self._set_output(output, lambda: output_payload)
        finally:
            latency_ms = (time.perf_counter() - started) * 1000
            record = {
                "run_id": self.run_id,
                "node_name": name,
                "input_json": json.dumps(input_payload, default=str),
                "output_json": json.dumps(output_payload, default=str),
                "latency_ms": latency_ms,
                "token_estimate": estimate_tokens(input_payload) + estimate_tokens(output_payload),
            }
            self.records.append(record)
            if self.session is not None:
                self.session.add(AgentTrace(**record))
                self.session.commit()

    @staticmethod
    def _set_output(output: Any, _getter):
        # The context manager keeps this intentionally tiny; orchestration also records explicit traces.
        return output

    def log(self, node_name: str, input_payload: Any, output_payload: Any, latency_ms: float = 0) -> None:
        record = {
            "run_id": self.run_id,
            "node_name": node_name,
            "input_json": json.dumps(input_payload, default=str),
            "output_json": json.dumps(output_payload, default=str),
            "latency_ms": latency_ms,
            "token_estimate": estimate_tokens(input_payload) + estimate_tokens(output_payload),
        }
        self.records.append(record)
        if self.session is not None:
            self.session.add(AgentTrace(**record))
            self.session.commit()

