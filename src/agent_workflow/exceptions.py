"""Workflow-specific errors."""

from .reporting import ExecutionReport


class TaskExecutionError(RuntimeError):
    """Raised when a task fails during execution."""

    def __init__(
        self, task_name: str, *, report: ExecutionReport | None = None
    ) -> None:
        self.task_name = task_name
        self.report = report
        super().__init__(f"Task {task_name!r} failed")
