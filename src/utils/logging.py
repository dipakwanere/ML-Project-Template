import logging
import sys
from pathlib import Path


def setup_logging(log_file=None):
    """Set up logging to both console and optionally a file."""
    # Create logs directory if logging to file
    if log_file:
        log_dir = Path("artifacts/logs")
        log_dir.mkdir(parents=True, exist_ok=True)
        log_path = log_dir / log_file

    # Configure logging format
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # Set up root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)

    # Always log to console
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)

    # Optionally log to file
    if log_file:
        file_handler = logging.FileHandler(log_path)
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)

    return root_logger
