"""
LLM Response Model.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class LLMResponse:
    """
    Standard response from every LLM provider.
    """

    text: str
    success: bool = True
