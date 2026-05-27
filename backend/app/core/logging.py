import logging
import sys

def setup_logging() -> None:
    # Clear root handlers to avoid double logging issues
    logging.root.handlers = []
    
    log_format = "%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s"
    formatter = logging.Formatter(log_format)
    
    # Direct logs to standard output for container compatibility (Docker, Kubernetes)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    root_logger.addHandler(console_handler)
    
    # Set logging thresholds for external frameworks
    logging.getLogger("uvicorn.error").setLevel(logging.INFO)
    logging.getLogger("uvicorn.access").setLevel(logging.INFO)
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)

# Initialize logging configuration immediately on import
setup_logging()
logger = logging.getLogger("eventsphere")
