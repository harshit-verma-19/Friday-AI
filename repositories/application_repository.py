"""
Application repository.
"""

from models.application import Application


class ApplicationRepository:

    def __init__(self) -> None:

        self._applications: dict[str, Application] = {}

    def add(self, application: Application) -> None:

        self._applications[application.name.lower()] = application

    def get(self, name: str) -> Application | None:

        return self._applications.get(name.lower())

    def all(self) -> list[Application]:

        return list(self._applications.values())
