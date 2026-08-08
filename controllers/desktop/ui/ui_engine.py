"""
UI Automation Engine.
"""

import time

from controllers.desktop.ui.ui_action import UIAction
from controllers.desktop.ui.ui_sequence import UISequence
from controllers.desktop.ui.window_guard import WindowGuard


class UIEngine:

    def __init__(self, desktop):

        self._desktop = desktop
        self._guard = WindowGuard(desktop)

    def execute(self, action: UIAction):

        match action.action:

            case "move":

                self._desktop.mouse.move(
                    action.arguments["x"],
                    action.arguments["y"],
                )

            case "move_relative":

                bounds = self._desktop.windows.get_bounds(action.arguments["window"])

                if bounds is None:
                    raise RuntimeError(
                        f'Unable to find window "{action.arguments["window"]}"'
                    )

                self._desktop.mouse.move_relative_to_window(
                    bounds,
                    action.arguments["x"],
                    action.arguments["y"],
                )

            case "click":

                self._desktop.mouse.click()

            case "double_click":

                self._desktop.mouse.double_click()

            case "right_click":

                self._desktop.mouse.right_click()

            case "scroll":

                self._desktop.mouse.scroll(action.arguments["amount"])

            case "scroll_relative":

                bounds = self._desktop.windows.get_bounds(action.arguments["window"])

                if bounds is None:
                    raise RuntimeError(
                        f'Unable to find window "{action.arguments["window"]}"'
                    )

                self._desktop.mouse.scroll_relative_to_window(
                    bounds,
                    action.arguments["x"],
                    action.arguments["y"],
                    action.arguments["amount"],
                )

            case "focus":

                success = self._guard.focus(action.arguments["title"])

                if not success:

                    raise RuntimeError(f'Unable to focus "{action.arguments["title"]}"')

            case "type":

                self._desktop.keyboard.type_text(action.arguments["text"])

            case "keypress":

                self._desktop.keyboard.press(action.arguments["key"])

            case "hotkey":

                self._desktop.keyboard.hotkey(*action.arguments["keys"])

            case "wait":

                time.sleep(action.arguments["seconds"])

            case _:

                raise ValueError(f"Unknown UI action: {action.action}")

    def execute_sequence(
        self,
        sequence: UISequence,
    ):

        for action in sequence.actions:

            print(f"Executing: {action.action}")

            self.execute(action)
