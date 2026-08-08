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
        "move",
        {
            "x": 500,
            "y": 300,
        },
    )
)

sequence.add(
    UIAction(
        "click",
        {},
    )
)

sequence.add(
    UIAction(
        "type",
        {
            "text": "FRIDAY TARGET TEST",
        },
    )
)

desktop.ui.execute_sequence(sequence)

print("MOUSE TARGET TEST COMPLETE")