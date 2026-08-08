"""
Command router for F.R.I.D.A.Y.
"""

from typing import Callable


class CommandRouter:
    """
    Stores command handlers.
    """

    def __init__(self) -> None:

        self._commands: dict[str, Callable] = {}

    def register(
        self,
        command: str,
        handler: Callable,
    ) -> None:

        self._commands[command] = handler

    def execute(
        self,
        command: str,
    ) -> bool:

        handler = self._commands.get(command)

        if handler is None:
            return False

        handler()

        return True

    def commands(self) -> list[str]:

        return sorted(self._commands.keys())
