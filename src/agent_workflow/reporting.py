"""Immutable, payload-free metadata for a single workflow execution."""

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class TaskReport:
    """A task's outcome; index is its zero-based position in the workflow."""

    index: int
    name: str
    status: Literal["succeeded", "failed", "skipped"]
    elapsed_seconds: float | None
    error_type: str | None = None


@dataclass(frozen=True)
class ExecutionReport:
    """Timing and ordered task outcomes, without inputs or outputs."""

    status: Literal["succeeded", "failed"]
    elapsed_seconds: float
    tasks: tuple[TaskReport, ...]
