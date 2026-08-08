"""
Conversation history.
"""


class ChatHistory:

    def __init__(self):

        self._messages = []

    def add_user(self, text: str):

        self._messages.append(
            {
                "role": "user",
                "content": text,
            }
        )

    def add_assistant(self, text: str):

        self._messages.append(
            {
                "role": "assistant",
                "content": text,
            }
        )

    def messages(self):

        return list(self._messages)

    def clear(self):

        self._messages.clear()
