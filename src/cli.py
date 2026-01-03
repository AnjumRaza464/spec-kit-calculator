"""CLI interface module.

Handles command-line argument parsing, input validation, and result formatting.
"""

import re
from typing import Tuple

from src.calculator import add, subtract, multiply, divide


def parse_input(raw_input: str) -> Tuple[float, str, float]:
    """Parse CLI input into operands and operator.

    Supports flexible spacing: "5+3", "5 + 3", "  5   +   3  ", etc.

    Args:
        raw_input: Raw input string from command line

    Returns:
        Tuple of (operand1: float, operator: str, operand2: float)

    Raises:
        ValueError: If format is invalid or operands are not numeric
    """
    # Strip leading/trailing whitespace
    raw_input = raw_input.strip()

    # Use regex to parse: optional spaces, first number (including negative),
    # spaces, operator, spaces, second number (including negative), optional spaces
    pattern = r"^\s*(-?\d+\.?\d*)\s*([+\-*/])\s*(-?\d+\.?\d*)\s*$"
    match = re.match(pattern, raw_input)

    if not match:
        raise ValueError(f"Invalid input format: {raw_input}")

    try:
        operand1 = float(match.group(1))
        operator = match.group(2)
        operand2 = float(match.group(3))
    except ValueError as e:
        raise ValueError(f"Invalid numeric value: {e}")

    return (operand1, operator, operand2)


def validate_operator(operator: str) -> bool:
    """Check if operator is supported.

    Args:
        operator: The operator string

    Returns:
        True if operator in {'+', '-', '*', '/'}, False otherwise
    """
    return operator in {"+", "-", "*", "/"}


def calculate(raw_input: str) -> str:
    """Orchestrate parsing, validation, and calculation.

    Args:
        raw_input: Raw input string from CLI

    Returns:
        Formatted result string or error message

    Raises:
        None (all errors handled and returned as strings)
    """
    try:
        # Parse input
        operand1, operator, operand2 = parse_input(raw_input)

        # Validate operator
        if not validate_operator(operator):
            return f"Error: '{operator}' is not a supported operator (use +, -, *, /)"

        # Perform calculation
        if operator == "+":
            result = add(operand1, operand2)
        elif operator == "-":
            result = subtract(operand1, operand2)
        elif operator == "*":
            result = multiply(operand1, operand2)
        elif operator == "/":
            result = divide(operand1, operand2)
        else:
            # This should never happen if validate_operator works correctly
            return f"Error: '{operator}' is not a supported operator (use +, -, *, /)"

        # Format result
        # If result is a whole number, display as int; otherwise as float
        if isinstance(result, float) and result.is_integer():
            return str(int(result))
        else:
            return str(result)

    except ValueError as e:
        if "Cannot divide by zero" in str(e):
            return "Error: Cannot divide by zero"
        elif "Invalid input format" in str(e):
            return "Error: Invalid input format. Usage: <operand1> <operator> <operand2>"
        elif "Invalid numeric value" in str(e):
            # Extract the problematic value from error message
            return f"Error: Invalid numeric value"
        else:
            return f"Error: {e}"
    except Exception as e:
        return f"Error: An unexpected error occurred: {e}"
