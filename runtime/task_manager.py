"""Task manager for scheduling and running background tasks."""

from __future__ import annotations

from typing import Callable


class TaskManager:
    """Manages scheduled and background tasks."""

    def __init__(self) -> None:
        self._tasks: list[Callable[[], None]] = []

    def add_task(self, task: Callable[[], None]) -> None:
        self._tasks.append(task)

    def run_tasks(self) -> None:
        for task in list(self._tasks):
            task()
