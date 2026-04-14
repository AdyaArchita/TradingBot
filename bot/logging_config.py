import logging
import sys
from rich.logging import RichHandler
from rich.console import Console

def setup_logging(log_file: str = "trading_bot.log"):
    """
    Sets up a dual-logging system: 
    1. Rich console output for the user.
    2. Detailed file logging for debugging and audit.
    """
    # Create console
    console = Console()

    # Base logging configuration
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
        datefmt="[%X]",
        handlers=[
            RichHandler(console=console, rich_tracebacks=True, show_path=False),
            logging.FileHandler(log_file, mode='a', encoding='utf-8')
        ]
    )

    logger = logging.getLogger("trading_bot")
    logger.info("Logging initialized Successfully. Outputting to console and '%s'", log_file)
    return logger
