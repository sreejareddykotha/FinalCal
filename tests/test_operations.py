import pytest
from app.operations import OperationFactory
from app.exceptions import OperationError


@pytest.mark.parametrize("op,a,b,expected", [
    ("add", 2, 3, 5),
    ("subtract", 5, 2, 3),
    ("multiply", 2, 4, 8),
    ("power", 2, 3, 8),
    ("modulus", 10, 3, 1),
    ("int_divide", 7, 2, 3),
    ("percent", 50, 100, 50),
    ("abs_diff", 10, 4, 6),
])
def test_operations(op, a, b, expected):
    operation = OperationFactory.create(op)
    assert operation.execute(a, b) == expected


def test_divide():
    operation = OperationFactory.create("divide")
    assert operation.execute(10, 2) == 5


def test_divide_by_zero():
    operation = OperationFactory.create("divide")
    with pytest.raises(OperationError):
        operation.execute(10, 0)


def test_invalid_operation():
    with pytest.raises(OperationError):
        OperationFactory.create("invalid")