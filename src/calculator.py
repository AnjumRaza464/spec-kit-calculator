"""Core arithmetic operations module.

Pure functions for basic arithmetic: addition, subtraction, multiplication, division.
All functions are deterministic and side-effect-free.
"""


def add(a: float, b: float) -> float:
    """Add two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        Sum of a and b
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtract two numbers.

    Args:
        a: First operand (minuend)
        b: Second operand (subtrahend)

    Returns:
        Difference a - b
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        Product of a and b
    """
    return a * b


def divide(a: float, b: float) -> float:
    """Divide two numbers.

    Args:
        a: First operand (dividend)
        b: Second operand (divisor)

    Returns:
        Quotient a / b

    Raises:
        ValueError: If b is 0
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
