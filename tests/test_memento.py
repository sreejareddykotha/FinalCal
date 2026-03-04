from app.calculator_memento import HistoryManager


def test_memento_undo_redo():
    manager = HistoryManager()

    state1 = []
    state2 = ["a"]

    manager.save(state1)
    manager.save(state2)

    undo_state = manager.undo()
    assert undo_state == state1

    redo_state = manager.redo()
    assert redo_state == state2