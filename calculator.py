"""Калькулятор: сложение, умножение и деление."""


def add(a, b):
    """Возвращает сумму a и b."""
    return a + b


def multiply(a, b):
    """Возвращает произведение a и b."""
    return a * b


def divide(a, b):
    """Возвращает частное a / b."""
    if b == 0:
        return None
    return a / b
