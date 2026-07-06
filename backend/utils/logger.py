"""
logger.py

Central logging utility for ImpactAI.
"""

import logging
import os
from pathlib import Path

# ==========================================================
# Create Logs Directory
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "impactai.log"

# ==========================================================
# Logger Configuration
# ==========================================================

logger = logging.getLogger("ImpactAI")

logger.setLevel(logging.INFO)

# Prevent duplicate logs
if not logger.handlers:

    # ----------------------------
    # File Handler
    # ----------------------------

    file_handler = logging.FileHandler(
        LOG_FILE,
        encoding="utf-8"
    )

    file_handler.setLevel(logging.INFO)

    # ----------------------------
    # Console Handler
    # ----------------------------

    console_handler = logging.StreamHandler()

    console_handler.setLevel(logging.INFO)

    # ----------------------------
    # Formatter
    # ----------------------------

    formatter = logging.Formatter(

        "[%(asctime)s] "
        "[%(levelname)s] "
        "%(filename)s:%(lineno)d "
        "%(message)s",

        "%Y-%m-%d %H:%M:%S"

    )

    file_handler.setFormatter(formatter)

    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    logger.addHandler(console_handler)


# ==========================================================
# Helper Functions
# ==========================================================

def info(message: str):

    logger.info(message)


def warning(message: str):

    logger.warning(message)


def error(message: str):

    logger.error(message)


def debug(message: str):

    logger.debug(message)


def exception(message: str):

    logger.exception(message)