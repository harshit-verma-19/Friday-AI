"""
Application Manager.
"""

import subprocess
from pathlib import Path

from models.application import Application
from repositories.application_repository import ApplicationRepository


class ApplicationManager:

    def __init__(self):

        self.repository = ApplicationRepository()

        self.repository.add(
            Application(
                "Notepad",
                r"C:\Windows\System32\notepad.exe",
            )
        )

        self.repository.add(
            Application(
                "Chrome",
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            )
        )

    def launch(self, application: str) -> bool:

        application = application.lower()

        app = self.repository.get(application)

        if app is None:
            return False

        executable = Path(app.executable)

        if not executable.exists():
            return False

        subprocess.Popen([str(executable)])

        return True
