"""
LLM Manager.
"""

from ai.chat_history import ChatHistory
from ai.llm_response import LLMResponse
from ai.providers.dummy_provider import DummyProvider
from ai.providers.openai_compatible_provider import OpenAICompatibleProvider
from ai.response_parser import ResponseParser
from ai.system_prompt import SYSTEM_PROMPT


class LLMManager:

    def __init__(self, provider):

        self._provider = provider
        self._history = ChatHistory()

    def generate(
        self,
        prompt: str,
    ) -> LLMResponse:

        self._history.add_user(prompt)

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            }
        ]

        messages.extend(self._history.messages())

        try:

            response = self._provider.generate(
                prompt,
                messages,
            )

        except Exception as exc:

            print(f"[FRIDAY] AI provider failed: {exc}")

            print("[FRIDAY] Switching to LM Studio Provider...")

            try:

                self._provider = OpenAICompatibleProvider(
                    base_url="http://127.0.0.1:1234/v1",
                    api_key="lm-studio",
                    model="qwen/qwen3-4b-2507",
                )

                response = self._provider.generate(
                    prompt,
                    messages,
                )

            except Exception as lm_exc:

                print(f"[FRIDAY] LM Studio failed: {lm_exc}")

                print("[FRIDAY] Switching to Dummy Provider...")

                self._provider = DummyProvider()

                response = self._provider.generate(
                    prompt,
                    messages,
                )

        agent = ResponseParser.parse(response.text)

        self._history.add_assistant(response.text)

        return agent

    @property
    def provider_name(self):

        return self._provider.__class__.__name__

    @property
    def provider(self):

        return self._provider

    @property
    def history(self):

        return self._history
