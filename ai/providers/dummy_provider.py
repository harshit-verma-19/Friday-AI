"""
Dummy LLM Provider.
"""

from ai.base_llm import BaseLLM
from ai.llm_response import LLMResponse


class DummyProvider(BaseLLM):

    def generate(
        self,
        prompt: str,
        history: list[dict],
    ) -> LLMResponse:

        prompt = prompt.lower()

        if "notepad" in prompt:

            return LLMResponse(text="""
{
    "message":"Opening Notepad.",
    "actions":[
        {
            "skill":"open_application",
            "arguments":{
                "application":"notepad"
            }
        }
    ]
}
""".strip())

        if "chrome" in prompt:

            return LLMResponse(text="""
{
    "message":"Opening Chrome.",
    "actions":[
        {
            "skill":"open_application",
            "arguments":{
                "application":"chrome"
            }
        }
    ]
}
""".strip())

        if "calculator" in prompt:

            return LLMResponse(text="""
{
    "message":"Opening Calculator.",
    "actions":[
        {
            "skill":"open_application",
            "arguments":{
                "application":"calculator"
            }
        }
    ]
}
""".strip())

        return LLMResponse(text="""
{
    "message":"I don't have a desktop action for that yet.",
    "actions":[]
}
""".strip())
