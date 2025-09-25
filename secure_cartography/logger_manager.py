import logging
from typing import Optional, Callable


class CallbackHandler(logging.Handler):
    """A logging handler that invokes a callback for each log record.

    This is useful for redirecting log messages to a GUI or other non-standard
    output.
    """
    def __init__(self, callback: Callable):
        """Initializes the CallbackHandler.

        Args:
            callback (Callable): The callback function to invoke with log messages.
        """
        super().__init__()
        self.callback = callback

    def emit(self, record):
        """Emits a log record by invoking the callback.

        Args:
            record (logging.LogRecord): The log record to emit.
        """
        if self.callback:
            self.callback(self.format(record))

class LoggerManager:
    """A singleton manager for the application's logger.

    This class ensures that all parts of the application use the same logger instance,
    allowing for centralized configuration of log levels and handlers.
    """
    _instance = None
    _loggers = {}  # Track all loggers
    _current_level = logging.INFO  # Track current level

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(LoggerManager, cls).__new__(cls)
        return cls._instance

    def get_logger(self, callback=None):
        """Gets the singleton logger instance.

        If a callback is provided, it replaces any existing handlers with a new
        `CallbackHandler`.

        Args:
            callback (Optional[Callable]): A callback function to handle log messages.

        Returns:
            logging.Logger: The singleton logger instance.
        """
        name = 'NetworkMapper'  # Single logger name for all components

        if name not in self._loggers:
            # Create new logger
            logger = logging.getLogger(name)
            logger.propagate = False
            logger.setLevel(self._current_level)  # Use tracked level
            # Set root logger level too
            logging.getLogger().setLevel(self._current_level)
            self._loggers[name] = logger

        logger = self._loggers[name]

        if callback:
            # Clear existing handlers
            logger.handlers.clear()
            # Add new handler with callback
            handler = CallbackHandler(callback)
            handler.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
            handler.setLevel(self._current_level)  # Use tracked level
            logger.addHandler(handler)

        return logger

    def set_level(self, level: str):
        """Sets the logging level for all managed loggers.

        Args:
            level (str): The desired logging level (e.g., 'DEBUG', 'INFO').

        Raises:
            ValueError: If an invalid log level is provided.
        """
        # Validate level
        valid_levels = {'DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'}
        level_upper = level.upper()

        if level_upper not in valid_levels:
            raise ValueError(f'Invalid log level: {level}')

        numeric_level = getattr(logging, level_upper)
        self._current_level = numeric_level  # Store current level

        # Set root logger level
        logging.getLogger().setLevel(numeric_level)

        # Set level for ALL loggers and their handlers
        for logger in self._loggers.values():
            logger.setLevel(numeric_level)
            for handler in logger.handlers:
                handler.setLevel(numeric_level)
# Global instance
logger_manager = LoggerManager()
# Global instance
