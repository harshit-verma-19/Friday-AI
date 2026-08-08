"""
Input provider interface.

Every input source (CLI, voice, GUI, API)
must implement this interface.
"""

from abc import ABC, abstractmethod


class InputProvider(ABC):
    """
    Abstract input provider.
    """

    @abstractmethod
    def get_input(self) -> str:
        """
        Return the next user command.
        """
        raise NotImplementedError
