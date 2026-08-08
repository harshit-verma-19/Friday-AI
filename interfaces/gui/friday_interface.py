"""
WebView GUI interface for F.R.I.D.A.Y.
"""

from pathlib import Path

import webview

from core.command_processor import CommandProcessor


class FridayBridge:
    """Python API exposed to the JavaScript FRIDAY interface."""

    def __init__(self, processor: CommandProcessor) -> None:
        self.processor = processor

    def ping(self) -> str:
        return "FRIDAY BRIDGE ONLINE"

    def process_command(self, command: str) -> dict:
        """Send a command from the GUI to FRIDAY."""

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


class FridayInterface:
    """
    Main graphical interface for F.R.I.D.A.Y.

    Uses the existing Three.js orb through PyWebView.
    """

    def __init__(self, processor: CommandProcessor) -> None:
        self.processor = processor
        self.window = None

        self.web_dir = Path(__file__).resolve().parent / "web"
        self.index_file = self.web_dir / "index.html"

    def run(self) -> None:
        """Start the FRIDAY WebView interface."""

        if not self.index_file.exists():
            raise FileNotFoundError(f"FRIDAY interface not found: {self.index_file}")

        bridge = FridayBridge(self.processor)

        self.window = webview.create_window(
            "F.R.I.D.A.Y.",
            url=self.index_file.as_uri(),
            js_api=bridge,
            width=1280,
            height=760,
            min_size=(1000, 650),
            resizable=True,
            text_select=False,
        )

        webview.start(debug=True)

    def close(self) -> None:
        """Close the FRIDAY interface."""

        if self.window is not None:
            self.window.destroy()
