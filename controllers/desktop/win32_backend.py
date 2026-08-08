"""
Windows backend using pywin32.
"""

import win32con
import win32gui

from interfaces.desktop_backend import DesktopBackend


class Win32Backend(DesktopBackend):

    def initialize(self) -> None:
        print("Win32 backend initialized.")

    def shutdown(self) -> None:
        print("Win32 backend shut down.")

    def list_windows(self) -> list[str]:

        windows: list[str] = []

        def callback(hwnd, _):

            if not win32gui.IsWindowVisible(hwnd):
                return

            title = win32gui.GetWindowText(hwnd).strip()

            if title:
                windows.append(title)

        win32gui.EnumWindows(callback, None)

        return sorted(windows)

    def focus_window(self, title: str) -> bool:

        result = False

        def callback(hwnd, _):

            nonlocal result

            if result:
                return

            if not win32gui.IsWindowVisible(hwnd):
                return

            window_title = win32gui.GetWindowText(hwnd)

            if title.lower() in window_title.lower():

                win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
                win32gui.SetForegroundWindow(hwnd)

                result = True

        win32gui.EnumWindows(callback, None)

        return result

    def hotkey(
        self,
        *keys,
    ):

        import pyautogui

        pyautogui.hotkey(*keys)

    def get_window_bounds(
        self,
        title: str,
    ) -> tuple[int, int, int, int] | None:
        """
        Return a window's screen bounds as:
        (left, top, right, bottom).
        """

        result = None

        def callback(hwnd, _):

            nonlocal result

            if result is not None:
                return

            if not win32gui.IsWindowVisible(hwnd):
                return

            window_title = win32gui.GetWindowText(hwnd)

            if title.lower() in window_title.lower():

                result = win32gui.GetWindowRect(hwnd)

        win32gui.EnumWindows(callback, None)

        return result
