"""
Keyboard Manager
"""

import pyautogui


class KeyboardManager:

    def type_text(
        self,
        text: str,
        interval: float = 0.03,
    ) -> None:
        """
        Types text like a human.
        """
        pyautogui.write(
            text,
            interval=interval,
        )

    def press(self, key: str) -> None:
        pyautogui.press(key)

    def hotkey(self, *keys: str) -> None:
        pyautogui.hotkey(*keys)
