"""
Application repository.
"""

from models.application import Application


class ApplicationRepository:
    """
    Stores and resolves discovered applications.
    """

    def __init__(self) -> None:

        self._applications: dict[str, Application] = {}

    def add(
        self,
        application: Application,
    ) -> None:

        key = application.name.strip().lower()

        if not key:
            return

        self._applications[key] = application

    def get(
        self,
        name: str,
    ) -> Application | None:
        """
        Resolve an application by exact name or
        a unique partial name.
        """

        query = name.strip().lower()

        if not query:
            return None

        # Exact match first.
        application = self._applications.get(query)

        if application is not None:
            return application

        # Partial match.
        matches = [
            application
            for application in self._applications.values()
            if query in application.name.lower()
        ]

        # Only accept a partial match when it is
        # unambiguous.
        if len(matches) == 1:
            return matches[0]

        return None

    def all(self) -> list[Application]:
        """
        Return all registered applications.
        """

        return sorted(
            self._applications.values(),
            key=lambda application: application.name.lower(),
        )

    def count(self) -> int:
        """
        Return number of registered applications.
        """

        return len(self._applications)

    def clear(self) -> None:
        """
        Remove all registered applications.
        """

        self._applications.clear()
