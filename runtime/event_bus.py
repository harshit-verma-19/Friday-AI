"""Event bus for dispatching runtime events."""

from __future__ import annotations

from collections import defaultdict
from typing import Callable


class EventBus:
    """Simple publish/subscribe event bus."""

    def __init__(self) -> None:
        self._subscribers: dict[str, list[Callable[..., None]]] = defaultdict(list)

    def subscribe(self, event_name: str, handler: Callable[..., None]) -> None:
        self._subscribers[event_name].append(handler)

    def publish(self, event_name: str, *args: object, **kwargs: object) -> None:
        for handler in self._subscribers[event_name]:
            handler(*args, **kwargs)
