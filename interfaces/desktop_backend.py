"""
Abstract interface for desktop automation backends.
"""

from abc import ABC, abstractmethod


class DesktopBackend(ABC):

    @abstractmethod
    def initialize(self) -> None:
        pass

    @abstractmethod
    def shutdown(self) -> None:
        pass

    @abstractmethod
    def list_windows(self) -> list[str]:
        pass

    @abstractmethod
    def focus_window(self, title: str) -> bool:
        """
        Bring a window to the foreground.

        Returns:
            True if successful.
            False otherwise.
        """
        pass
