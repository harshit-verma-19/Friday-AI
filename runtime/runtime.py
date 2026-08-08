"""Runtime orchestration for FRIDAY."""

from __future__ import annotations

from typing import Any


class Runtime:
    """Represents the FRIDAY runtime environment."""

    def __init__(self, context: Any) -> None:
        self.context = context
        self._running = False

    def start(self) -> None:
        """Start the runtime."""
        self._running = True

    def stop(self) -> None:
        """Stop the runtime."""
        self._running = False

    def is_running(self) -> bool:
        """Return whether the runtime is currently running."""
        return self._running
