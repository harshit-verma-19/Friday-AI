"""Event types used across FRIDAY."""

from dataclasses import dataclass


@dataclass
class Event:
    name: str
    payload: dict | None = None
