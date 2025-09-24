from loguru import logger
import sys
from pathlib import Path

# Configure logger
def setup_logger(log_file: str = "errors.log"):
    """Setup loguru logger with file output."""
    # Remove default sink and add custom ones
    logger.remove()
    logger.add(sys.stdout, level="INFO", format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}")
    logger.add(Path(log_file), level="ERROR", rotation="1 week", retention="30 days", format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}")

# Setup on import
setup_logger()

# Convenience functions
def log_info(msg: str):
    logger.info(msg)

def log_error(msg: str, exc_info: bool = True):
    logger.error(msg, exc_info=exc_info)

def log_debug(msg: str):
    logger.debug(msg)