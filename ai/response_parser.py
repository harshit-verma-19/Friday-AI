"""
AI Response Parser.
"""

import json

from ai.action_converter import ActionConverter
from ai.agent_response import AgentResponse


class ResponseParser:

    @staticmethod
    def parse(text: str) -> AgentResponse:

        data = json.loads(text)

        return AgentResponse(
            message=data.get("message", ""),
            plan=ActionConverter.convert(data.get("actions", [])),
            success=True,
        )
