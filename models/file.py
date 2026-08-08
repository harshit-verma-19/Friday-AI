"""
File model for F.R.I.D.A.Y.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class File:
    """
    Represents a discovered file.
    """

    name: str
    path: Path
    extension: str
    size: int
    modified: float
