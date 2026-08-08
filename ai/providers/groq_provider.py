"""
Groq Provider.
"""

from groq import Groq

from ai.base_llm import BaseLLM
from ai.llm_response import LLMResponse


class GroqProvider(BaseLLM):

    def __init__(
        self,
        api_key: str,
        model: str,
    ) -> None:

        self._client = Groq(
            api_key=api_key,
        )

        self._model = model

    def generate(
        self,
        prompt: str,
        history: list[dict],
    ) -> LLMResponse:

        response = self._client.chat.completions.create(
            model=self._model,
            messages=history,
            temperature=0.2,
        )

        text = response.choices[0].message.content or ""

        return LLMResponse(text=text.strip())
