from time import perf_counter

from controllers.desktop.desktop_engine import DesktopEngine
from controllers.desktop.ui.ui_action import UIAction
from controllers.desktop.ui.ui_sequence import UISequence

desktop = DesktopEngine()

sequence = UISequence()

sequence.add(UIAction("type", {"text": "Hello"}))
sequence.add(UIAction("wait", {"seconds": 2}))
sequence.add(UIAction("type", {"text": " World"}))

input("Click inside Notepad, then press Enter here...")

start = perf_counter()

desktop.ui.execute_sequence(sequence)

print(f"Elapsed: {perf_counter() - start:.2f} seconds")
