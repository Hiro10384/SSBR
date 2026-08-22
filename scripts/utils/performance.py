"""Lightweight per-stage timing helpers for RAG/QA diagnostics."""

from __future__ import annotations

import time
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any, Dict, Iterator, List


@dataclass
class StageTiming:
    """Accumulates stage timings in milliseconds."""

    stages: Dict[str, float] = field(default_factory=dict)
    events: List[Dict[str, Any]] = field(default_factory=list)

    @contextmanager
    def time(self, name: str, **metadata: Any) -> Iterator[None]:
        started = time.perf_counter()
        try:
            yield
        finally:
            elapsed_ms = (time.perf_counter() - started) * 1000
            self.add(name, elapsed_ms, **metadata)

    def add(self, name: str, elapsed_ms: float, **metadata: Any) -> None:
        self.stages[name] = self.stages.get(name, 0.0) + elapsed_ms
        event = {"stage": name, "elapsed_ms": round(elapsed_ms, 2)}
        if metadata:
            event.update(metadata)
        self.events.append(event)

    def merge(self, prefix: str, other: "StageTiming | Dict[str, Any] | None") -> None:
        if other is None:
            return
        if isinstance(other, StageTiming):
            data = other.to_dict()
        else:
            data = other
        for name, elapsed in data.get("stages", {}).items():
            self.stages[f"{prefix}.{name}"] = self.stages.get(f"{prefix}.{name}", 0.0) + float(elapsed)
        for event in data.get("events", []):
            copied = dict(event)
            copied["stage"] = f"{prefix}.{copied.get('stage', '')}"
            self.events.append(copied)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "stages": {name: round(value, 2) for name, value in self.stages.items()},
            "events": list(self.events),
            "total_ms": round(sum(self.stages.values()), 2),
        }
