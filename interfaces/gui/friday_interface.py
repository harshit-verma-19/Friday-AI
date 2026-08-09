"""
WebView GUI interface for F.R.I.D.A.Y.
"""

from pathlib import Path

import webview

from core.command_processor import CommandProcessor
from interfaces.gui.web.friday_bridge import FridayBridge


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
