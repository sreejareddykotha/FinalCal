import math
from app.exceptions import OperationError


class Operation:
    def execute(self, a, b):
        raise NotImplementedError


class Add(Operation):
    def execute(self, a, b):
        return a + b


class Subtract(Operation):
    def execute(self, a, b):
        return a - b


class Multiply(Operation):
    def execute(self, a, b):
        return a * b


class Divide(Operation):
    def execute(self, a, b):
        if b == 0:
            raise OperationError("Division by zero")
        return a / b


class Power(Operation):
    def execute(self, a, b):
        return a ** b


class Root(Operation):
    def execute(self, a, b):
        if b == 0:
            raise OperationError("Root cannot be zero")
        return a ** (1 / b)


class Modulus(Operation):
    def execute(self, a, b):
        if b == 0:
            raise OperationError("Division by zero")
        return a % b


class IntDivide(Operation):
    def execute(self, a, b):
        if b == 0:
            raise OperationError("Division by zero")
        return a // b


class Percent(Operation):
    def execute(self, a, b):
        if b == 0:
            raise OperationError("Division by zero")
        return (a / b) * 100


class AbsDiff(Operation):
    def execute(self, a, b):
        return abs(a - b)


class OperationFactory:
    _operations = {
        "add": Add,
        "subtract": Subtract,
        "multiply": Multiply,
        "divide": Divide,
        "power": Power,
        "root": Root,
        "modulus": Modulus,
        "int_divide": IntDivide,
        "percent": Percent,
        "abs_diff": AbsDiff,
    }

    @classmethod
    def create(cls, name):
        if name not in cls._operations:
            raise OperationError("Invalid operation")
        return cls._operations[name]()