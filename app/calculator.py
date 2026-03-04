from app.operations import OperationFactory
from app.calculation import Calculation
from app.history import History
from app.calculator_memento import HistoryManager
from app.calculator_config import Config


class Calculator:
    def __init__(self):
        self.history = History()
        self.memento = HistoryManager()
        self._observers = []

        # Save initial empty state
        self.memento.save(self.history.records)

    # ------------------------
    # Observer Methods
    # ------------------------
    def attach(self, observer):
        self._observers.append(observer)

    def notify(self, calculation):
        for observer in self._observers:
            observer.update(calculation)

    # ------------------------
    # Core Operation Execution
    # ------------------------
    def perform(self, operation_name, a, b):
        operation = OperationFactory.create(operation_name)

        result = operation.execute(a, b)
        result = round(result, Config.PRECISION)

        # Clean float display (5.0 -> 5)
        if isinstance(result, float) and result.is_integer():
            result = int(result)

        calculation = Calculation(operation_name, a, b, result)

        # Add to history
        self.history.add(calculation)

        # Save new state AFTER modification
        self.memento.save(self.history.records)

        # Notify observers
        self.notify(calculation)

        return result

    # ------------------------
    # Undo / Redo
    # ------------------------
    def undo(self):
        state = self.memento.undo()
        if state is not None:
            self.history.records = state

    def redo(self):
        state = self.memento.redo()
        if state is not None:
            self.history.records = state