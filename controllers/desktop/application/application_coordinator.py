"""
Application Coordinator

Coordinates application launching and window management.
"""

import time

from controllers.desktop.application.application_manager import (
    ApplicationManager,
)
from controllers.desktop.window_manager import WindowManager


class ApplicationCoordinator:

    def __init__(self) -> None:

        self._applications = ApplicationManager()
        self._windows = WindowManager()

    def open(self, name: str) -> bool:
        """
        Open an application if needed.
        """

        if self._windows.exists(name):

            return self._windows.focus(name)

        launched = self._applications.launch(name)

        if not launched:
            return False

        time.sleep(1)

        self._windows.focus(name)

        return True
