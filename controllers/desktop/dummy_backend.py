"""
Dummy desktop backend.

Used during early development before integrating
real desktop automation.
"""

from interfaces.desktop_backend import DesktopBackend


class DummyBackend(DesktopBackend):
    """
    Temporary backend implementation.
    """

    def initialize(self) -> None:
        print("Desktop backend initialized.")

    def shutdown(self) -> None:
        print("Desktop backend shut down.")
