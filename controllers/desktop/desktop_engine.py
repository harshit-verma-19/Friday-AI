"""
Desktop Engine

Single entry point for all desktop-related capabilities.
"""

from controllers.desktop.application.application_coordinator import (
    ApplicationCoordinator,
)
from controllers.desktop.ui.ui_engine import UIEngine
from controllers.desktop.window_manager import WindowManager
from controllers.keyboard.keyboard_manager import KeyboardManager
from controllers.mouse.mouse_manager import MouseManager


class DesktopEngine:
    """
    Coordinates desktop managers.
    """

    def __init__(self) -> None:
        self.applications = ApplicationCoordinator()
        self.windows = WindowManager()
        self.mouse = MouseManager()
        self.keyboard = KeyboardManager()
        self.ui = UIEngine(self)

    def initialize(self) -> None:
        """
        Initialize desktop subsystem.
        """
        pass

    def shutdown(self) -> None:
        """
        Shutdown desktop subsystem.
        """
        pass
