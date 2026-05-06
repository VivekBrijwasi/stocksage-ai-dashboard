import logging
import os

LOG_DIR = "logs"
LOG_FILE = "stocksage.log"

# Create logs folder if not exists
os.makedirs(LOG_DIR, exist_ok=True)


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)

    # Prevent duplicate logs
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    # =========================
    # FORMAT
    # =========================
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # =========================
    # CONSOLE HANDLER
    # =========================
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # =========================
    # FILE HANDLER
    # =========================
    file_handler = logging.FileHandler(f"{LOG_DIR}/{LOG_FILE}")
    file_handler.setFormatter(formatter)

    # =========================
    # ADD HANDLERS
    # =========================
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger