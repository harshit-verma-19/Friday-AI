"""
Custom exceptions for F.R.I.D.A.Y.
"""


class FridayError(Exception):
    """
    Base exception for the application.
    """

    pass


class ConfigurationError(FridayError):
    """
    Raised when configuration cannot be loaded.
    """

    pass


class InitializationError(FridayError):
    """
    Raised when application initialization fails.
    """

    pass


class SkillError(FridayError):
    """
    Raised by skills.
    """

    pass


class DesktopError(FridayError):
    """
    Raised by desktop controllers.
    """

    pass
