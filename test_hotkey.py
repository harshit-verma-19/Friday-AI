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
            "text": "FIRST LINE\nSECOND LINE\nTHIRD LINE",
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
        "hotkey",
        {
            "keys": ["ctrl", "a"],
        },
    )
)

desktop.ui.execute_sequence(sequence)

print("HOTKEY TEST COMPLETE")
