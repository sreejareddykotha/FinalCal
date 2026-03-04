import os
import logging
import pytest
from app.observers import LoggingObserver, AutoSaveObserver
from app.logger import setup_logger
from app.history import History
from app.calculation import Calculation
from app.operations import Root, OperationFactory
from app.exceptions import OperationError
from app.calculator_repl import run


# -------------------------------------------------
# Logging Observer Test (Proper Logging Reset)
# -------------------------------------------------
def test_logging_observer(tmp_path, monkeypatch):
    from app.calculator_config import Config

    # Remove existing handlers to allow reconfiguration
    for handler in logging.root.handlers[:]:
        logging.root.removeHandler(handler)

    monkeypatch.setattr(Config, "LOG_DIR", tmp_path)

    setup_logger()

    observer = LoggingObserver()
    calc = Calculation("add", 2, 3, 5)

    observer.update(calc)

    log_file = os.path.join(tmp_path, "calculator.log")

    # Flush logs
    logging.shutdown()

    assert os.path.exists(log_file)


# -------------------------------------------------
# Auto Save Observer Test
# -------------------------------------------------
def test_auto_save_observer(tmp_path, monkeypatch):
    from app.calculator_config import Config

    monkeypatch.setattr(Config, "HISTORY_DIR", tmp_path)
    monkeypatch.setattr(Config, "AUTO_SAVE", True)

    history = History()
    observer = AutoSaveObserver(history)

    calc = Calculation("add", 2, 3, 5)
    history.add(calc)
    observer.update(calc)

    file_path = os.path.join(tmp_path, "history.csv")

    assert os.path.exists(file_path)


# -------------------------------------------------
# Root Edge Cases
# -------------------------------------------------
def test_root_zero_error():
    root = Root()
    with pytest.raises(OperationError):
        root.execute(5, 0)


def test_root_operation():
    operation = OperationFactory.create("root")
    assert round(operation.execute(9, 2), 2) == 3.0


# -------------------------------------------------
# REPL Import Coverage
# -------------------------------------------------
def test_repl_import():
    assert callable(run)


# -------------------------------------------------
# REPL Execution Flow Simulation
# -------------------------------------------------
def test_repl_basic_flow(monkeypatch):
    # Simulate user inputs
    inputs = iter(["add", "2", "3", "exit"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    # Silence print output during test
    monkeypatch.setattr("builtins.print", lambda *args, **kwargs: None)

    run()