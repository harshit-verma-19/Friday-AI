"""
Configuration loader for F.R.I.D.A.Y.
"""

import json
import os
from pathlib import Path

from dotenv import load_dotenv
from core.constants import CONFIG_FILE
from core.exceptions import ConfigurationError

load_dotenv()


class Settings:

    _config = None

    @classmethod
    def load(cls):

        if cls._config is None:

            path = Path(CONFIG_FILE)

            if not path.exists():
                raise ConfigurationError(f"Configuration file not found: {path}")

            try:

                with open(path, "r", encoding="utf-8") as file:
                    cls._config = json.load(file)

            except Exception as exc:
                raise ConfigurationError(str(exc)) from exc

            cls._config.setdefault("llm_provider", "groq")
            cls._config["groq_api_key"] = os.getenv(
                "GROQ_API_KEY",
                cls._config.get("groq_api_key", ""),
            )
            cls._config.setdefault(
                "groq_model",
                "openai/gpt-oss-120b",
            )
            cls._config.setdefault(
                "lmstudio_base_url",
                "http://127.0.0.1:1234/v1",
            )
            cls._config.setdefault(
                "lmstudio_model",
                "qwen/qwen3-4b-2507",
            )
            cls._config.setdefault(
                "lmstudio_api_key",
                "lm-studio",
            )

        return cls._config

    @classmethod
    def get(cls):
        return cls.load()
