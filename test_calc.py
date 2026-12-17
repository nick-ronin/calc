import pytest

from calc import calculate


def test_addition():
    assert calculate(5, 3, "+") == 8


def test_subtraction():
    assert calculate(5, 3, "-") == 2


def test_multiplication():
    assert calculate(5, 3, "*") == 15


def test_division():
    assert calculate(6, 3, "/") == 2


def test_division_by_zero():
    with pytest.raises(ValueError):
        calculate(5, 0, "/")


def test_unknown_operation():
    with pytest.raises(ValueError):
        calculate(5, 3, "%")