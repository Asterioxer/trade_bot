import logging
import os

def get_logger(name: str) -> logging.Logger:
    """
    Returns a configured logger with console (INFO) and file (DEBUG) handlers.
    Format: "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Avoid duplicate handlers if get_logger is called multiple times for the same logger name
    if not logger.handlers:
        formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")

        # Console handler (INFO)
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        # File handler (DEBUG)
        log_file = "trading_bot.log"
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
