class CalculatorMemento:
    def __init__(self, state):
        self._state = state.copy()

    def get_state(self):
        return self._state.copy()


class HistoryManager:
    def __init__(self):
        self._undo_stack = []
        self._redo_stack = []

    def save(self, state):
        # Always push a snapshot
        self._undo_stack.append(CalculatorMemento(state))
        self._redo_stack.clear()

    def undo(self):
        if len(self._undo_stack) < 2:
            return None

        # Move current state to redo stack
        self._redo_stack.append(self._undo_stack.pop())

        # Return previous state
        return self._undo_stack[-1].get_state()

    def redo(self):
        if not self._redo_stack:
            return None

        memento = self._redo_stack.pop()
        self._undo_stack.append(memento)

        return memento.get_state()