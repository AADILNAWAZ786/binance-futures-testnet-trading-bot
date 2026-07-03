import logging
import os


LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "trading.log")


# Create logs directory if it doesn't exist
os.makedirs(LOG_DIR, exist_ok=True)


def get_logger(name: str = "trading_bot"):
    """
    Returns a configured logger.
    """

    logger = logging.getLogger(name)

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger