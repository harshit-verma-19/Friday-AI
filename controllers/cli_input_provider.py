"""
CLI input provider.
"""

from interfaces.input_provider import InputProvider


class CLIInputProvider(InputProvider):
    """
    Reads commands from the terminal.
    """

    def get_input(self) -> str:
        return input("\nFRIDAY > ")
