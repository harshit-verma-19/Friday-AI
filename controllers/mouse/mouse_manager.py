"""
Mouse Manager.

Provides high-level mouse control.
"""

import pyautogui
import win32api
import win32con


class MouseManager:

    def position(self) -> tuple[int, int]:
        return pyautogui.position()

    def move(
        self,
        x: int,
        y: int,
        duration: float = 0.25,
    ) -> None:
        """
        Move the mouse to the given screen position.
        """
        pyautogui.moveTo(
            x,
            y,
            duration=duration,
        )

    def click(self) -> None:
        pyautogui.click()

    def double_click(self) -> None:
        pyautogui.doubleClick()

    def right_click(self) -> None:
        pyautogui.rightClick()

    def scroll(self, amount: int) -> None:
        """
        Scroll using the native Windows mouse-wheel event.

        Positive values scroll up.
        Negative values scroll down.
        """
        win32api.mouse_event(
            win32con.MOUSEEVENTF_WHEEL,
            0,
            0,
            amount * 120,
            0,
        )