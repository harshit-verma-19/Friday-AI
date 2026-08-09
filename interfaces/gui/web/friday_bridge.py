from core.command_processor import CommandProcessor
from core.service_keys import ServiceKeys


class FridayBridge:
    """
    Python <-> JavaScript bridge for the FRIDAY WebView interface.
    """

    def __init__(self, processor: CommandProcessor):
        self.processor = processor

    def ping(self) -> str:
        return "FRIDAY BRIDGE ONLINE"

    def process_command(self, command: str) -> dict:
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

    def speak(self, text: str) -> dict:
        """
        Generate FRIDAY speech using Piper.
        """

        try:
            context = self.processor.context
            tts = context.get(ServiceKeys.TTS)

            audio_path = tts.synthesize(text)

            return {
                "success": True,
                "audio": audio_path,
            }

        except Exception as exc:
            return {
                "success": False,
                "audio": "",
                "error": str(exc),
            }
