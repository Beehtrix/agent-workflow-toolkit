"""Named, synchronous units of work."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Task:
    """Wrap a callable that accepts one value and returns one value."""

    name: str
    function: Callable[[Any], Any]

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Task name must be a non-empty string")
        if not callable(self.function):
            raise TypeError("Task function must be callable")

    def run(self, value: Any) -> Any:
        return self.function(value)
