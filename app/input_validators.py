from app.exceptions import ValidationError
from app.calculator_config import Config


def validate_number(value):
    try:
        number = float(value)
    except ValueError:
        raise ValidationError("Input must be numeric")

    if abs(number) > Config.MAX_INPUT_VALUE:
        raise ValidationError("Input exceeds maximum allowed value")

    return number