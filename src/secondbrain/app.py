import sys
from typing import TYPE_CHECKING

from loguru import logger

if TYPE_CHECKING:
    from loguru import Record

LEVEL_ABBREVIATIONS = {
    "TRACE": "TRC",
    "DEBUG": "DBG",
    "INFO": "INF",
    "SUCCESS": "SUC",
    "WARNING": "WRN",
    "ERROR": "ERR",
    "CRITICAL": "CRT",
}

LOG_TEMPLATE = (
    "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
    "<level>{level_short}</level> | "
    "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
    "<level>{message}</level>\n{exception}"
)


def log_format(record: "Record") -> str:
    """Build the log template, injecting a 3-character level code.

    Used as the ``format`` callable for every loguru handler. It adds a
    ``level_short`` key to ``record`` — ``INF``, ``WRN``, ``ERR`` and friends —
    then returns the template that consumes it. Levels outside
    ``LEVEL_ABBREVIATIONS`` fall back to the first three characters of the
    level name.

    Colour tags are part of the template; loguru strips them automatically for
    non-tty sinks, so the same template serves the console and the log file.

    Args:
        record: The loguru record being formatted. Mutated in place to add the
            ``level_short`` key.

    Returns:
        str: The format template string for this record.
    """
    name = record["level"].name
    record["level_short"] = LEVEL_ABBREVIATIONS.get(name, name[:3].upper())
    return LOG_TEMPLATE


def configure_logging():
    """Configure loguru for console and file logging.

    Removes the default handler and sets up:
    - stderr handler at LOG_LEVEL (default: INFO, configurable via env var)
    - File handler at DEBUG level writing to LOG_FILE (default: app.log)
    """
    import os

    log_level = os.environ.get("LOG_LEVEL", "INFO")
    log_file = os.environ.get("LOG_FILE", "app.log")
    logger.remove()
    logger.add(sys.stderr, level=log_level, format=log_format)
    logger.add(
        log_file, level="DEBUG", rotation="50 KB", retention=1, format=log_format
    )


@logger.catch
def main():
    """Run the application.

    Configures logging and prints a greeting to verify the setup works.
    """
    configure_logging()
    logger.info("Hello from secondbrain!")
