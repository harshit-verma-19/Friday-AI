"""
Represents a complete execution plan.
"""

from dataclasses import dataclass, field

from models.action import Action


@dataclass(slots=True)
class ActionPlan:
    """
    Ordered list of actions.
    """

    actions: list[Action] = field(default_factory=list)

    def add(self, action: Action) -> None:
        self.actions.append(action)

    def is_empty(self) -> bool:
        return len(self.actions) == 0
