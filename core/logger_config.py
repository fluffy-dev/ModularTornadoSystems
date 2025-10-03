import logging
import sys

def setup_logger() -> logging.Logger:
    """Configures and returns a logger for the application.

    The logger is configured to output messages to both a file (results/test_log.log)
    and the console (stdout). It logs messages of INFO level and above.

    Returns:
        logging.Logger: The configured logger instance.
    """
    logger = logging.getLogger("TestFramework")
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers if called multiple times
    if logger.hasHandlers():
        logger.handlers.clear()

    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # File handler
    file_handler = logging.FileHandler("results/test_log.log", mode='w')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # Console handler
    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(formatter)
    logger.addHandler(stream_handler)

    return logger