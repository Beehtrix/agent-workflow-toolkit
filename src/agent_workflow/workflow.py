"""A minimal synchronous sequential workflow runner."""

from collections.abc import Iterable
from typing import Any

from .exceptions import TaskExecutionError
from .tasks import Task


class Workflow:
    """Run tasks in order, passing each result to the next task."""

    def __init__(self, tasks: Iterable[Task]) -> None:
        self._tasks = tuple(tasks)
        if not all(isinstance(task, Task) for task in self._tasks):
            raise TypeError("Workflow requires Task instances")

    def run(self, value: Any) -> Any:
        for task in self._tasks:
            try:
                value = task.run(value)
            except Exception as exc:
                raise TaskExecutionError(task.name) from exc
        return value
