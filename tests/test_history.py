import os
from app.history import History
from app.calculation import Calculation
from app.calculator_config import Config


def test_history_add_and_clear():
    history = History()
    calc = Calculation("add", 2, 3, 5)
    history.add(calc)

    assert len(history.records) == 1

    history.clear()
    assert len(history.records) == 0


def test_save_and_load_csv(tmp_path, monkeypatch):
    monkeypatch.setattr(Config, "HISTORY_DIR", tmp_path)

    history = History()
    calc = Calculation("add", 2, 3, 5)
    history.add(calc)
    history.save_to_csv()

    new_history = History()
    new_history.load_from_csv()

    assert len(new_history.records) == 1
    assert new_history.records[0].operation == "add"