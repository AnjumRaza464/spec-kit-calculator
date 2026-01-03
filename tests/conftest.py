"""Pytest configuration and fixtures for CLI Calculator tests."""

import pytest
from typing import List, Tuple


@pytest.fixture
def sample_operands() -> Tuple[float, float, float, float]:
    """Sample numeric operands for testing.

    Returns:
        Tuple of (positive_int, negative_int, positive_float, negative_float)
    """
    return (5.0, -3.0, 2.5, -1.5)


@pytest.fixture
def sample_operators() -> Tuple[str, str, str, str]:
    """Sample operators for testing.

    Returns:
        Tuple of (+, -, *, /)
    """
    return ("+", "-", "*", "/")


@pytest.fixture
def valid_operator_symbols() -> List[str]:
    """Valid operator symbols that should be accepted.

    Returns:
        List of valid operators
    """
    return ["+", "-", "*", "/"]


@pytest.fixture
def invalid_operator_symbols() -> List[str]:
    """Invalid operator symbols that should be rejected.

    Returns:
        List of invalid operators
    """
    return ["%", "^", "//", "**", "=", "&", "|", "!", "@"]
