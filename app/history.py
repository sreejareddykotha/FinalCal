import os
import pandas as pd
from app.calculation import Calculation
from app.calculator_config import Config


class History:
    def __init__(self):
        self.records = []

    def add(self, calculation):
        if len(self.records) >= Config.MAX_HISTORY_SIZE:
            self.records.pop(0)
        self.records.append(calculation)

    def clear(self):
        self.records.clear()

    def save_to_csv(self):
        os.makedirs(Config.HISTORY_DIR, exist_ok=True)
        file_path = os.path.join(Config.HISTORY_DIR, "history.csv")

        df = pd.DataFrame([c.to_dict() for c in self.records])
        df.to_csv(file_path, index=False)

    def load_from_csv(self):
        file_path = os.path.join(Config.HISTORY_DIR, "history.csv")

        if not os.path.exists(file_path):
            return

        df = pd.read_csv(file_path)

        self.records = [
            Calculation(row["operation"], row["a"], row["b"], row["result"])
            for _, row in df.iterrows()
        ]