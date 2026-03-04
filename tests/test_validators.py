import pytest
from app.input_validators import validate_number
from app.exceptions import ValidationError


def test_valid_number():
    assert validate_number("10") == 10.0


def test_invalid_number():
    with pytest.raises(ValidationError):
        validate_number("abc")


def test_exceed_max(monkeypatch):
    from app.calculator_config import Config
    monkeypatch.setattr(Config, "MAX_INPUT_VALUE", 5)

    with pytest.raises(ValidationError):
        validate_number("10")