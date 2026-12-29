"""
Centralized logging configuration for the Employee Management System.

Logs are written to both the terminal and a rotating log file.
"""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

# Store log files in the project's root-level logs directory.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOG_DIRECTORY = PROJECT_ROOT / "logs"
LOG_FILE = LOG_DIRECTORY / "app.log"


def configure_logging() -> None:
    """
    Configure application-wide logging.

    Creates the logs directory when it does not exist and configures
    console and rotating file handlers.

    Raises:
        OSError: If the log directory or log file cannot be accessed.
    """
    try:
        LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)

        log_format = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        log_formatter = logging.Formatter(log_format)

        root_logger = logging.getLogger()
        root_logger.setLevel(logging.INFO)

        # Avoid adding duplicate handlers during repeated configuration.
        if not any(
            isinstance(handler, RotatingFileHandler)
            and Path(handler.baseFilename) == LOG_FILE.resolve()
            for handler in root_logger.handlers
        ):
            file_handler = RotatingFileHandler(
                LOG_FILE,
                maxBytes=5 * 1024 * 1024,
                backupCount=3,
                encoding="utf-8",
            )
            file_handler.setFormatter(log_formatter)
            root_logger.addHandler(file_handler)

        # Add a console handler only if one is not already configured.
        if not any(type(handler) is logging.StreamHandler for handler in root_logger.handlers):
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(log_formatter)
            root_logger.addHandler(console_handler)

    except OSError:
        logging.getLogger(__name__).exception("Failed to configure application logging.")
        raise
