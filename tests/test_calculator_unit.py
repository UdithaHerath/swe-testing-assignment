import pytest
from quick_calc.calculator import add, subtract, multiply, divide, clear

def test_add_two_integers():
    assert add(5, 3) == 8

def test_subtract_two_integers():
    assert subtract(10, 4) == 6

def test_multiply_two_integers():
    assert multiply(6, 7) == 42

def test_divide_two_integers():
    assert divide(10, 2) == 5

def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

def test_negative_numbers():
    assert add(-5, 3) == -2

def test_decimal_numbers():
    assert multiply(2.5, 4) == 10.0

def test_large_numbers():
    assert add(99999, 1) == 100000

def test_clear_returns_zero():
    assert clear() == 0.0

def test_add_negative_numbers():
    assert add(-5, -3) == -8


def test_multiply_by_zero():
    assert multiply(7, 0) == 0