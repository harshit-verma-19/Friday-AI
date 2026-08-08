"""
File Discovery for F.R.I.D.A.Y.

Discovers user-accessible files from common Windows
locations and collects useful metadata.
"""

from pathlib import Path

from models.file import File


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

    def discover(self) -> list[File]:
        """
        Discover files and collect metadata.
        """

        discovered: dict[str, File] = {}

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
            discovered.values(),
            key=lambda file: str(file.path).lower(),
        )

    def _scan_directory(
        self,
        directory: Path,
        discovered: dict[str, File],
    ) -> None:
        """
        Recursively scan a directory.

        Inaccessible files/directories are skipped.
        """

        try:

            for entry in directory.iterdir():

                try:

                    if entry.is_file():

                        file = self._create_file(entry)

                        if file is not None:

                            key = str(file.path).lower()

                            discovered[key] = file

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

    @staticmethod
    def _create_file(
        path: Path,
    ) -> File | None:
        """
        Create a File model from a filesystem path.
        """

        try:

            stat = path.stat()

            return File(
                name=path.name,
                path=path,
                extension=path.suffix.lower(),
                size=stat.st_size,
                modified=stat.st_mtime,
            )

        except (
            OSError,
            PermissionError,
        ):
            return None
