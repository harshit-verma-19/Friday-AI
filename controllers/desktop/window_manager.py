"""
Window Manager

Owns all high-level window operations.
"""

from controllers.desktop.win32_backend import Win32Backend


class WindowManager:
    """
    High-level window operations.
    """

    def __init__(self) -> None:
        self._backend = Win32Backend()

    def list(self) -> list[str]:
        """
        Return all visible windows.
        """
        return self._backend.list_windows()

    def exists(self, title: str) -> bool:
        """
        Check if a window exists.
        """
        windows = self.list()

        title = title.lower()

        return any(title in window.lower() for window in windows)

    def focus(self, title: str) -> bool:
        """
        Focus a window if it exists.
        """

        if not self.exists(title):
            return False

        return self._backend.focus_window(title)

    def get_bounds(
        self,
        title: str,
    ) -> tuple[int, int, int, int] | None:
        """
        Return the screen bounds of a window.
        """

        return self._backend.get_window_bounds(title)
