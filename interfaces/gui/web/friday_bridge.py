from core.command_processor import CommandProcessor


class FridayBridge:
    """
    Python <-> JavaScript bridge for the FRIDAY WebView interface.
    """

    def __init__(self, processor: CommandProcessor):
        self.processor = processor

    def ping(self) -> str:
        return "FRIDAY BRIDGE ONLINE"

    def process_command(self, command: str) -> dict:
        """
        Send a command to the existing FRIDAY command processor.

        This first version keeps the existing processor untouched.
        """
        command = command.strip()

        if not command:
            return {
                "running": True,
                "message": "",
            }

        try:
            return self.processor.process(command)

        except Exception as exc:
            return {
                "running": True,
                "message": f"FRIDAY encountered an error: {exc}",
            }
