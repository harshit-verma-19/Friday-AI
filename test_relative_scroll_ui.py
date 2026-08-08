from controllers.desktop.desktop_engine import DesktopEngine
from controllers.desktop.ui.ui_action import UIAction
from controllers.desktop.ui.ui_sequence import UISequence

desktop = DesktopEngine()

sequence = UISequence()

sequence.add(
    UIAction(
        "focus",
        {
            "title": "Notepad",
        },
    )
)

sequence.add(
    UIAction(
        "wait",
        {
            "seconds": 1,
        },
    )
)

sequence.add(
    UIAction(
        "scroll_relative",
        {
            "window": "Notepad",
            "x": 0.5,
            "y": 0.5,
            "amount": -5,
        },
    )
)

desktop.ui.execute_sequence(sequence)

print("RELATIVE SCROLL UI TEST PASSED")
