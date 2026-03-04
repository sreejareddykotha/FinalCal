class OperationError(Exception):
    """Raised when an invalid mathematical operation occurs."""
    pass


class ValidationError(Exception):
    """Raised when user input is invalid."""
    pass


class HistoryError(Exception):
    """Raised for history-related failures."""
    pass