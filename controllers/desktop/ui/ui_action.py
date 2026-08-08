"""
UI Action Model.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class UIAction:

    action: str

    arguments: dict
