from abc import ABC, abstractmethod


class Planner(ABC):
    @abstractmethod
    def plan(self, goal: str) -> list:
        raise NotImplementedError
