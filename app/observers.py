import logging
from app.calculator_config import Config


class LoggingObserver:
    def update(self, calculation):
        logging.info(
            f"{calculation.operation} {calculation.a} {calculation.b} = {calculation.result}"
        )


class AutoSaveObserver:
    def __init__(self, history):
        self.history = history

    def update(self, calculation):
        if Config.AUTO_SAVE:
            self.history.save_to_csv()