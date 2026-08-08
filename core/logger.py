"""
Logging module for F.R.I.D.A.Y.
"""

from pathlib import Path
import logging

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "friday.log"


class Logger:
    """
    Singleton logger used throughout the application.
    """

    _logger = None

    @classmethod
    def get_logger(cls) -> logging.Logger:
        if cls._logger is None:

            logger = logging.getLogger("FRIDAY")
            logger.setLevel(logging.INFO)

            formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

            file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
            file_handler.setFormatter(formatter)

            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)

            logger.addHandler(file_handler)
            logger.addHandler(console_handler)

            cls._logger = logger

        return cls._logger
