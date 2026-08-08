"""
Service Registry for F.R.I.D.A.Y.
"""

from typing import Any


class ServiceRegistry:
    """
    Stores and provides access to application-wide services.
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
        Retrieve a registered service.
        """
        if name not in self._services:
            raise KeyError(f"Service '{name}' is not registered.")

        return self._services[name]

    def has(self, name: str) -> bool:
        """
        Check if a service exists.
        """
        return name in self._services
