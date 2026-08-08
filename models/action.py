"""
Represents one executable action.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class Action:
    """
    One executable action.
    """

    skill: str
    arguments: dict = field(default_factory=dict)
