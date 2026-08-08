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
        "type",
        {
            "text": "DOUBLE CLICK TEST",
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
        "double_click",
        {},
    )
)

desktop.ui.execute_sequence(sequence)

print("DOUBLE CLICK TEST COMPLETE")
