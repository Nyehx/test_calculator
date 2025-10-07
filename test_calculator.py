import pytest
from calculator import Calculator

@pytest.fixture
def calc():
    return Calculator()


# --- Основные операции ---

def test_add(calc):
    assert calc.add(2, 3) == 5

def test_subtract(calc):
    assert calc.subtract(10, 4) == 6

def test_multiply(calc):
    assert calc.multiply(3, 5) == 15

def test_divide(calc):
    assert calc.divide(10, 2) == 5

def test_power(calc):
    assert calc.power(2, 3) == 8
    assert calc.power(5, 0) == 1

def test_sqrt(calc):
    assert calc.sqrt(9) == 3

# --- Граничные и ошибочные случаи ---

def test_divide_by_zero(calc):
    with pytest.raises(ValueError, match="Деление на ноль"):
        calc.divide(5, 0)

def test_sqrt_negative(calc):
    with pytest.raises(ValueError):
        calc.sqrt(-4)


