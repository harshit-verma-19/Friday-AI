"""Scheduler for managing timed runtime operations."""

from __future__ import annotations

from typing import Callable


class Scheduler:
    """Provides a simple interface for scheduling tasks."""

    def __init__(self) -> None:
        self._scheduled: list[tuple[Callable[[], None], int]] = []

    def schedule(self, task: Callable[[], None], interval_seconds: int) -> None:
        self._scheduled.append((task, interval_seconds))

    def get_scheduled(self) -> list[tuple[Callable[[], None], int]]:
        return list(self._scheduled)
