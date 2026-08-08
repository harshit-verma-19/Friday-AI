"""
UI Action Sequence.
"""

from dataclasses import dataclass, field

from controllers.desktop.ui.ui_action import UIAction


@dataclass(slots=True)
class UISequence:

    actions: list[UIAction] = field(default_factory=list)

    def add(
        self,
        action: UIAction,
    ) -> None:

        self.actions.append(action)
