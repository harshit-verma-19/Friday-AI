"""
Desktop controller interface for F.R.I.D.A.Y.
"""

from abc import ABC, abstractmethod


class DesktopController(ABC):
    """
    Abstract interface for desktop interaction.
    """

    @abstractmethod
    def move_mouse(self, x: int, y: int) -> None:
        pass

    @abstractmethod
    def left_click(self) -> None:
        pass

    @abstractmethod
    def right_click(self) -> None:
        pass

    @abstractmethod
    def double_click(self) -> None:
        pass

    @abstractmethod
    def type_text(self, text: str) -> None:
        pass

    @abstractmethod
    def press_key(self, key: str) -> None:
        pass

    @abstractmethod
    def take_screenshot(self):
        pass
