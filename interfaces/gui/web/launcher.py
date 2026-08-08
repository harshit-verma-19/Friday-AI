import os
import webview

from core.command_processor import CommandProcessor
from interfaces.gui.web.friday_bridge import FridayBridge

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(BASE_DIR, "index.html")


def main(processor: CommandProcessor):
    bridge = FridayBridge(processor)

    webview.create_window(
        "F.R.I.D.A.Y.",
        url=HTML_FILE,
        js_api=bridge,
        width=1280,
        height=760,
        min_size=(1000, 650),
        resizable=True,
    )

    webview.start(debug=True)


if __name__ == "__main__":
    raise RuntimeError(
        "launcher.py must be started by FridayApp with a CommandProcessor."
    )
