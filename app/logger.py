import logging
import os
from app.calculator_config import Config


def setup_logger():
    os.makedirs(Config.LOG_DIR, exist_ok=True)

    log_path = os.path.join(Config.LOG_DIR, "calculator.log")

    logging.basicConfig(
        filename=log_path,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )