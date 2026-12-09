"""Калькулятор: сложение, вычитание, умножение и деление."""


def add(a, b):
    """Возвращает сумму a и b."""
    return a + b


def subtract(a, b):
    """Возвращает разность a и b."""
    return a - b


def multiply(a, b):
    """Возвращает произведение a и b."""
    return a * b


def divide(a, b):
    """Возвращает частное a / b.

    Raises:
        ZeroDivisionError: если делитель равен нулю.
    """
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно")
    return a / b
