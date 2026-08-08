"""Dispatcher for routing runtime messages or commands."""

from __future__ import annotations

from typing import Any, Callable


class Dispatcher:
    """Routes messages and commands to registered handlers."""

    def __init__(self) -> None:
        self._handlers: dict[str, Callable[..., Any]] = {}

    def register(self, name: str, handler: Callable[..., Any]) -> None:
        self._handlers[name] = handler

    def dispatch(self, name: str, *args: object, **kwargs: object) -> Any:
        if name not in self._handlers:
            raise KeyError(f"No handler registered for {name}")
        return self._handlers[name](*args, **kwargs)
