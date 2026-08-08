"""Lifecycle hooks for application startup and shutdown."""

from __future__ import annotations

from typing import Callable


class Lifecycle:
    """Manages lifecycle hooks for startup and shutdown."""

    def __init__(self) -> None:
        self._startup_hooks: list[Callable[[], None]] = []
        self._shutdown_hooks: list[Callable[[], None]] = []

    def on_startup(self, hook: Callable[[], None]) -> None:
        self._startup_hooks.append(hook)

    def on_shutdown(self, hook: Callable[[], None]) -> None:
        self._shutdown_hooks.append(hook)

    def startup(self) -> None:
        for hook in self._startup_hooks:
            hook()

    def shutdown(self) -> None:
        for hook in self._shutdown_hooks:
            hook()
