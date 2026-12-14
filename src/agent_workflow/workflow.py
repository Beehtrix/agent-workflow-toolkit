"""A synchronous sequential workflow runner with optional execution reports."""

from collections.abc import Iterable
from time import perf_counter
from typing import Any

from .exceptions import TaskExecutionError
from .reporting import ExecutionReport, TaskReport
from .tasks import Task


class Workflow:
    """Run tasks in order, passing each result to the next task."""

    def __init__(self, tasks: Iterable[Task]) -> None:
        self._tasks = tuple(tasks)
        if not all(isinstance(task, Task) for task in self._tasks):
            raise TypeError("Workflow requires Task instances")

    def run(self, value: Any) -> Any:
        """Return the final value, without collecting execution metadata."""
        result, _ = self._execute(value, track=False)
        return result

    def run_with_report(self, value: Any) -> tuple[Any, ExecutionReport]:
        """Return (output, report); on task failure, raise with a report."""
        result, report = self._execute(value, track=True)
        assert report is not None
        return result, report

    def _execute(
        self, value: Any, *, track: bool
    ) -> tuple[Any, ExecutionReport | None]:
        reports: list[TaskReport] = []
        started = perf_counter() if track else 0.0

        for index, task in enumerate(self._tasks):
            task_started = perf_counter() if track else 0.0
            try:
                value = task.run(value)
            except Exception as exc:
                report = None
                if track:
                    reports.append(
                        TaskReport(
                            index, task.name, "failed",
                            perf_counter() - task_started, type(exc).__name__,
                        )
                    )
                    reports.extend(
                        TaskReport(i, skipped.name, "skipped", None)
                        for i, skipped in enumerate(
                            self._tasks[index + 1:], start=index + 1
                        )
                    )
                    report = ExecutionReport(
                        "failed", perf_counter() - started, tuple(reports)
                    )
                raise TaskExecutionError(task.name, report=report) from exc
            if track:
                reports.append(
                    TaskReport(
                        index, task.name, "succeeded",
                        perf_counter() - task_started,
                    )
                )

        report = (
            ExecutionReport("succeeded", perf_counter() - started, tuple(reports))
            if track else None
        )
        return value, report
