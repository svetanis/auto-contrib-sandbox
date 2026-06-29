import pytest
from calculator import Calculator


def test_subtract():
    calc = Calculator()
    assert calc.subtract(10, 5) == 5
    assert calc.subtract(0, 0) == 0


def test_add():
    calc = Calculator()
    assert calc.add(2, 3) == 5
    assert calc.add(0, 0) == 0
    assert calc.add(-1, 1) == 0


def test_multiply():
    calc = Calculator()
    assert calc.multiply(3, 4) == 12
    assert calc.multiply(0, 5) == 0
    assert calc.multiply(-2, 3) == -6


def test_divide():
    calc = Calculator()
    assert calc.divide(10, 2) == 5.0
    assert calc.divide(9, 3) == 3.0


def test_divide_by_zero():
    calc = Calculator()
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calc.divide(10, 0)
