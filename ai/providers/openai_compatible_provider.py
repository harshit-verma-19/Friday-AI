"""
OpenAI Compatible Provider.

Supports LM Studio and any OpenAI-compatible API.
"""

from openai import OpenAI

from ai.base_llm import BaseLLM
from ai.llm_response import LLMResponse


class OpenAICompatibleProvider(BaseLLM):

    def __init__(
        self,
        base_url: str,
        api_key: str,
        model: str,
    ) -> None:

        self._client = OpenAI(
            base_url=base_url,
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
