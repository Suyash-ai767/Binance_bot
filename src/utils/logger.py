import logging
import sys

def setup_logger():
    """
    Configures and returns a structured logger for the bot.
    Logs are directed to both bot.log and the console.
    """
    logger = logging.getLogger('BinanceBotLogger')
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        # Formatter for structured logging (Timestamp | Level | Message)
        formatter = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

        # File Handler: Writes all logs to bot.log (must be run from project root)
        file_handler = logging.FileHandler('bot.log')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        # Stream Handler: Prints logs to the console
        stream_handler = logging.StreamHandler(sys.stdout)
        stream_handler.setFormatter(formatter)
        logger.addHandler(stream_handler)
    
    return logger