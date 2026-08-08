"""
File Discovery for F.R.I.D.A.Y.

Discovers user-accessible files from common Windows
locations without scanning the entire system drive.
"""

from pathlib import Path


class FileDiscovery:
    """
    Discovers files from configured user locations.
    """

    DEFAULT_LOCATIONS = (
        Path.home() / "Desktop",
        Path.home() / "Documents",
        Path.home() / "Downloads",
        Path.home() / "Pictures",
        Path.home() / "Videos",
        Path.home() / "OneDrive",
    )

    def __init__(
        self,
        locations: tuple[Path, ...] | None = None,
    ) -> None:

        self.locations = locations if locations is not None else self.DEFAULT_LOCATIONS

    def discover(self) -> list[Path]:
        """
        Discover files from all configured locations.

        Returns:
            Sorted list of discovered file paths.
        """

        discovered: set[Path] = set()

        for location in self.locations:

            if not location.exists():
                continue

            if not location.is_dir():
                continue

            self._scan_directory(
                location,
                discovered,
            )

        return sorted(
            discovered,
            key=lambda path: str(path).lower(),
        )

    def _scan_directory(
        self,
        directory: Path,
        discovered: set[Path],
    ) -> None:
        """
        Recursively scan a directory.

        Inaccessible directories are skipped instead
        of terminating the entire discovery process.
        """

        try:

            for entry in directory.iterdir():

                try:

                    if entry.is_file():
                        discovered.add(entry)

                    elif entry.is_dir():

                        self._scan_directory(
                            entry,
                            discovered,
                        )

                except (
                    OSError,
                    PermissionError,
                ):
                    continue

        except (
            OSError,
            PermissionError,
        ):
            return
