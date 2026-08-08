"""
Desktop manager.
"""

from interfaces.desktop_backend import DesktopBackend


class DesktopManager:

    def __init__(self, backend: DesktopBackend):

        self.backend = backend

    def initialize(self):

        self.backend.initialize()

    def shutdown(self):

        self.backend.shutdown()

    def list_windows(self):

        return self.backend.list_windows()

    def focus_window(self, title: str) -> bool:
        """
        Focus a window.
        """
        return self.backend.focus_window(title)
