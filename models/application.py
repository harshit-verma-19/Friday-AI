"""
Application model.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class Application:
    """
    Represents an installed desktop application.
    """

    name: str
    executable: str
    installed: bool = True
