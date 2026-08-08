"""
Provider Factory.
"""

from ai.providers.dummy_provider import DummyProvider
from ai.providers.groq_provider import GroqProvider
from ai.providers.openai_compatible_provider import OpenAICompatibleProvider


class ProviderFactory:

    @staticmethod
    def create(config):

        if isinstance(config, dict):
            provider = config["llm_provider"].lower()

            if provider == "dummy":
                return DummyProvider()

            if provider == "groq":

                try:
                    return GroqProvider(
                        api_key=config["groq_api_key"],
                        model=config["groq_model"],
                    )

                except Exception:
                    print("[FRIDAY] Groq unavailable. Falling back to Dummy provider.")
                    return DummyProvider()

            if provider == "lmstudio":

                return OpenAICompatibleProvider(
                    base_url=config["lmstudio_base_url"],
                    api_key=config["lmstudio_api_key"],
                    model=config["lmstudio_model"],
                )

        else:

            provider = config.llm_provider.lower()

            if provider == "dummy":
                return DummyProvider()

            if provider == "groq":

                try:
                    return GroqProvider(
                        api_key=config.groq_api_key,
                        model=config.groq_model,
                    )

                except Exception:
                    print("[FRIDAY] Groq unavailable. Falling back to Dummy provider.")
                    return DummyProvider()

            if provider == "lmstudio":

                return OpenAICompatibleProvider(
                    base_url=config.lmstudio_base_url,
                    api_key=config.lmstudio_api_key,
                    model=config.lmstudio_model,
                )

        raise ValueError(f"Unknown provider: {provider}")
