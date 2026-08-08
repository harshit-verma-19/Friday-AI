"""
Base Skill for F.R.I.D.A.Y.
"""

from abc import ABC, abstractmethod
from typing import Any


class BaseSkill(ABC):
    """
    Base class for every FRIDAY skill.
    """

    def __init__(self, registry) -> None:
        self.registry = registry

    @property
    @abstractmethod
    def name(self) -> str:
        """
        Name of the skill.
        """
        pass

    @abstractmethod
    def execute(self, *args: Any, **kwargs: Any) -> Any:
        """
        Execute the skill.
        """
        pass
