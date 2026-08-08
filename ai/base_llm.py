"""
Base interface for all LLM providers.
"""

from abc import ABC, abstractmethod

from ai.llm_response import LLMResponse


class BaseLLM(ABC):

    @abstractmethod
    def generate(
        self,
        prompt: str,
        history: list[dict],
    ) -> LLMResponse:
        raise NotImplementedError
