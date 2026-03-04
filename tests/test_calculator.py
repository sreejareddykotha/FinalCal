from app.calculator import Calculator


def test_perform_add():
    calc = Calculator()
    result = calc.perform("add", 2, 3)
    assert result == 5
    assert len(calc.history.records) == 1


def test_undo_redo():
    calc = Calculator()
    calc.perform("add", 2, 3)
    calc.perform("multiply", 2, 3)

    assert len(calc.history.records) == 2

    calc.undo()
    assert len(calc.history.records) == 1

    calc.redo()
    assert len(calc.history.records) == 2