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

    def move_relative_to_window(
        self,
        bounds: tuple[int, int, int, int],
        x: float,
        y: float,
        duration: float = 0.25,
    ) -> None:
        """
        Move the mouse to a normalized position inside a window.

        x and y must be between 0.0 and 1.0.
        """

        if not 0.0 <= x <= 1.0:
            raise ValueError("Relative x must be between 0.0 and 1.0")

        if not 0.0 <= y <= 1.0:
            raise ValueError("Relative y must be between 0.0 and 1.0")

        left, top, right, bottom = bounds

        width = right - left
        height = bottom - top

        target_x = int(left + (width * x))
        target_y = int(top + (height * y))

        self.move(
            target_x,
            target_y,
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

    def scroll_relative_to_window(
        self,
        bounds: tuple[int, int, int, int],
        x: float,
        y: float,
        amount: int,
    ) -> None:
        """
        Move the mouse to a relative position inside a window
        and perform a Windows-native scroll.

        x and y must be between 0.0 and 1.0.
        """

        self.move_relative_to_window(
            bounds,
            x,
            y,
        )

        self.scroll(amount)
