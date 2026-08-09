"""
Application Discovery for F.R.I.D.A.Y.
"""

import subprocess
import shutil
from pathlib import Path

from models.application import Application


class ApplicationDiscovery:
    """
    Discovers launchable applications from Windows
    shortcut locations.
    """

    ALLOWED_EXTENSIONS = {
        ".exe",
        ".com",
        ".bat",
        ".cmd",
    }

    START_MENU_LOCATIONS = [
        Path(r"C:\ProgramData\Microsoft\Windows" r"\Start Menu\Programs"),
        Path.home()
        / "AppData"
        / "Roaming"
        / "Microsoft"
        / "Windows"
        / "Start Menu"
        / "Programs",
    ]

    def discover(self) -> list[Application]:
        """
        Discover launchable applications.
        """

        locations = [
            *self.START_MENU_LOCATIONS,
            self._get_desktop_location(),
            Path(r"C:\Users\Public\Desktop"),
        ]

        shortcuts: list[Path] = []
        seen_shortcuts: set[str] = set()

        for location in locations:

            if not location.exists():
                continue

            for shortcut in location.rglob("*.lnk"):

                key = str(shortcut).lower()

                if key in seen_shortcuts:
                    continue

                seen_shortcuts.add(key)
                shortcuts.append(shortcut)

        if not shortcuts:
            return []

        targets = self._resolve_shortcuts(shortcuts)

        applications: dict[str, Application] = {}

        for shortcut, target in zip(
            shortcuts,
            targets,
        ):

            if target is None:
                continue

            path = Path(target)

            if not path.exists():
                continue

            if path.suffix.lower() not in self.ALLOWED_EXTENSIONS:
                continue

            name = shortcut.stem.strip()

            if not name:
                continue

            key = name.lower()

            if key in applications:
                continue

            applications[key] = Application(
                name=name,
                executable=str(path),
            )

        # Add Windows executables that are directly
        # resolvable through the system PATH.
        path_candidates = [
            "notepad.exe",
            "calc.exe",
            "mspaint.exe",
        ]

        for executable_name in path_candidates:

            executable = shutil.which(executable_name)

            if not executable:
                continue

            path = Path(executable)

            if not path.exists():
                continue

            name = path.stem.strip()

            if not name:
                continue

            key = name.lower()

            if key in applications:
                continue

            applications[key] = Application(
                name=name,
                executable=str(path),
            )

        return sorted(
            applications.values(),
            key=lambda app: app.name.lower(),
        )

    @staticmethod
    def _get_desktop_location() -> Path:
        """
        Ask Windows for the actual Desktop location.

        This supports normal Desktop locations as well as
        redirected locations such as OneDrive\Desktop.
        """

        script = "[Environment]::GetFolderPath(" "'Desktop'" ")"

        try:

            result = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-NonInteractive",
                    "-Command",
                    script,
                ],
                capture_output=True,
                text=True,
                timeout=5,
            )

        except (
            OSError,
            subprocess.SubprocessError,
        ):

            return Path.home() / "Desktop"

        if result.returncode != 0:
            return Path.home() / "Desktop"

        desktop = result.stdout.strip()

        if not desktop:
            return Path.home() / "Desktop"

        return Path(desktop)

    @staticmethod
    def _resolve_shortcuts(
        shortcuts: list[Path],
    ) -> list[str | None]:
        """
        Resolve all shortcuts using one PowerShell
        process instead of one process per shortcut.
        """

        if not shortcuts:
            return []

        paths = [str(path).replace("'", "''") for path in shortcuts]

        powershell_array = ",".join(f"'{path}'" for path in paths)

        script = f"""
$paths = @({powershell_array})

$shell = New-Object -ComObject WScript.Shell

foreach ($path in $paths) {{

    try {{

        $shortcut = $shell.CreateShortcut($path)

        Write-Output $shortcut.TargetPath

    }}
    catch {{

        Write-Output ""

    }}

}}
"""

        try:

            result = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-NonInteractive",
                    "-Command",
                    script,
                ],
                capture_output=True,
                text=True,
                timeout=15,
            )

        except (
            OSError,
            subprocess.SubprocessError,
        ):

            return [None] * len(shortcuts)

        if result.returncode != 0:
            return [None] * len(shortcuts)

        output = result.stdout.splitlines()

        output += [""] * (len(shortcuts) - len(output))

        return [target.strip() or None for target in output[: len(shortcuts)]]
