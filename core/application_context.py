"""
Application context for F.R.I.D.A.Y.

The ApplicationContext stores and provides access to
application-wide services and managers.
"""

from typing import Any


class ApplicationContext:
    """
    Central runtime context for the application.
    """

    def __init__(self) -> None:
        self._services: dict[str, Any] = {}

    def register(self, name: str, service: Any) -> None:
        """
        Register a service.
        """
        self._services[name] = service

    def get(self, name: str) -> Any:
        """
        Get a registered service.
        """
        if name not in self._services:
            raise KeyError(f"'{name}' is not registered.")

        return self._services[name]

    def has(self, name: str) -> bool:
        """
        Check if a service exists.
        """
        return name in self._services
