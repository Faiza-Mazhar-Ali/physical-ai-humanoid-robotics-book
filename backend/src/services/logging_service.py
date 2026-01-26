import logging
from datetime import datetime
from typing import Dict, Any


class LoggingService:
    """
    A simple logging service for the application
    """
    
    def __init__(self):
        # Configure the logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('app.log'),
                logging.StreamHandler()  # Also log to console
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def log_info(self, message: str, extra: Dict[str, Any] = None):
        """Log an info message"""
        if extra:
            message = f"{message} | Extra: {extra}"
        self.logger.info(message)
    
    def log_error(self, message: str, extra: Dict[str, Any] = None):
        """Log an error message"""
        if extra:
            message = f"{message} | Extra: {extra}"
        self.logger.error(message)
    
    def log_warning(self, message: str, extra: Dict[str, Any] = None):
        """Log a warning message"""
        if extra:
            message = f"{message} | Extra: {extra}"
        self.logger.warning(message)
    
    def log_debug(self, message: str, extra: Dict[str, Any] = None):
        """Log a debug message"""
        if extra:
            message = f"{message} | Extra: {extra}"
        self.logger.debug(message)


# Create a global instance of the logging service
logging_service = LoggingService()