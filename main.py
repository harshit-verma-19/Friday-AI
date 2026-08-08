"""
F.R.I.D.A.Y.
Friendly Robotic Intelligent Desktop Assistant for You

Entry point of the application.
"""

from core.app import FridayApp


def main() -> None:
    """
    Starts the FRIDAY application.
    """
    app = FridayApp()
    app.run()


if __name__ == "__main__":
    main()
