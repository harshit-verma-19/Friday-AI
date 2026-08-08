"""
File Repository for F.R.I.D.A.Y.

Stores discovered files and provides fast local
search operations.
"""

from pathlib import Path

from models.file import File


class FileRepository:
    """
    In-memory registry of discovered files.
    """

    def __init__(self) -> None:

        self._files: dict[str, File] = {}

    def add(
        self,
        file: File,
    ) -> None:
        """
        Add or replace a file in the registry.
        """

        key = str(file.path).lower()

        if not key:
            return

        self._files[key] = file

    def get(
        self,
        path: str | Path,
    ) -> File | None:
        """
        Retrieve a file by its complete path.
        """

        key = str(path).strip().lower()

        if not key:
            return None

        return self._files.get(key)

    def all(self) -> list[File]:
        """
        Return all registered files.
        """

        return sorted(
            self._files.values(),
            key=lambda file: str(file.path).lower(),
        )

    def search(
        self,
        query: str,
    ) -> list[File]:
        """
        Search files by filename or path.

        Matching is case-insensitive and supports
        partial queries.
        """

        query = query.strip().lower()

        if not query:
            return []

        return [
            file
            for file in self._files.values()
            if query in file.name.lower() or query in str(file.path).lower()
        ]

    def by_extension(
        self,
        extension: str,
    ) -> list[File]:
        """
        Return files with a specific extension.
        """

        extension = extension.strip().lower()

        if not extension:
            return []

        if not extension.startswith("."):
            extension = f".{extension}"

        return sorted(
            [
                file
                for file in self._files.values()
                if file.extension.lower() == extension
            ],
            key=lambda file: str(file.path).lower(),
        )

    def count(self) -> int:
        """
        Return number of registered files.
        """

        return len(self._files)

    def clear(self) -> None:
        """
        Clear the registry.
        """

        self._files.clear()
