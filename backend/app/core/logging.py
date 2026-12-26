import os
import logging
from logging.handlers import RotatingFileHandler

LOGS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "logs"))
os.makedirs(LOGS_DIR, exist_ok=True)

def setup_logging() -> None:
    """Configures structured, rotated logging output channels for console, application files, errors, and audits."""
    log_format = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(name)s:%(lineno)d] - %(message)s"
    )

    # Root Logger Setup
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    root_logger.handlers.clear()

    # 1. Console Stream Handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(log_format)
    root_logger.addHandler(console_handler)

    # 2. General Application log file
    app_handler = RotatingFileHandler(
        os.path.join(LOGS_DIR, "sys_app.log"),
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8"
    )
    app_handler.setFormatter(log_format)
    app_handler.setLevel(logging.INFO)
    root_logger.addHandler(app_handler)

    # 3. Error stream log file
    err_handler = RotatingFileHandler(
        os.path.join(LOGS_DIR, "sys_err.log"),
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8"
    )
    err_handler.setFormatter(log_format)
    err_handler.setLevel(logging.ERROR)
    root_logger.addHandler(err_handler)

    # 4. Audit Logger (propagate=False prevents mixing with general log streams)
    audit_logger = logging.getLogger("audit")
    audit_logger.setLevel(logging.INFO)
    audit_logger.propagate = False
    
    audit_handler = RotatingFileHandler(
        os.path.join(LOGS_DIR, "sys_audit.log"),
        maxBytes=5 * 1024 * 1024,
        backupCount=10,
        encoding="utf-8"
    )
    audit_handler.setFormatter(logging.Formatter("[%(asctime)s] [AUDIT] - %(message)s"))
    audit_logger.addHandler(audit_handler)
