"""Workflow-specific errors."""


class TaskExecutionError(RuntimeError):
    """Raised when a task fails during execution."""

    def __init__(self, task_name: str) -> None:
        self.task_name = task_name
        super().__init__(f"Task {task_name!r} failed")
