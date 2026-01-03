"""Unit tests for calculator arithmetic operations.

Tests are written first (red phase), then implementation follows (green phase).
"""

import pytest
from src.calculator import add, subtract, multiply, divide


class TestAddition:
    """Tests for the add() function."""

    def test_add_positive_integers(self) -> None:
        """Test adding two positive integers."""
        assert add(5, 3) == 8
        assert add(1, 1) == 2
        assert add(10, 20) == 30

    def test_add_with_negatives(self) -> None:
        """Test adding with negative operands."""
        assert add(-5, 3) == -2
        assert add(5, -3) == 2
        assert add(-5, -3) == -8

    def test_add_floats(self) -> None:
        """Test adding floating-point numbers."""
        assert add(2.5, 3.5) == 6.0
        assert add(1.1, 2.2) == pytest.approx(3.3)
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_add_with_zero(self) -> None:
        """Test adding with zero."""
        assert add(5, 0) == 5
        assert add(0, 5) == 5
        assert add(0, 0) == 0


class TestSubtraction:
    """Tests for the subtract() function."""

    def test_subtract_positive_integers(self) -> None:
        """Test subtracting two positive integers."""
        assert subtract(10, 4) == 6
        assert subtract(5, 5) == 0
        assert subtract(20, 10) == 10

    def test_subtract_with_negatives(self) -> None:
        """Test subtracting with negative operands."""
        assert subtract(-5, 3) == -8
        assert subtract(5, -3) == 8
        assert subtract(-5, -3) == -2

    def test_subtract_floats(self) -> None:
        """Test subtracting floating-point numbers."""
        assert subtract(5.5, 2.5) == 3.0
        assert subtract(1.1, 0.1) == pytest.approx(1.0)
        assert subtract(3.0, 1.5) == 1.5

    def test_subtract_with_zero(self) -> None:
        """Test subtracting with zero."""
        assert subtract(5, 0) == 5
        assert subtract(0, 5) == -5
        assert subtract(0, 0) == 0


class TestMultiplication:
    """Tests for the multiply() function."""

    def test_multiply_positive_integers(self) -> None:
        """Test multiplying two positive integers."""
        assert multiply(7, 6) == 42
        assert multiply(3, 4) == 12
        assert multiply(5, 0) == 0

    def test_multiply_with_negatives(self) -> None:
        """Test multiplying with negative operands."""
        assert multiply(-5, 3) == -15
        assert multiply(5, -3) == -15
        assert multiply(-5, -3) == 15

    def test_multiply_floats(self) -> None:
        """Test multiplying floating-point numbers."""
        assert multiply(2.5, 4.0) == 10.0
        assert multiply(1.5, 2.0) == 3.0
        assert multiply(0.5, 0.5) == 0.25

    def test_multiply_by_zero(self) -> None:
        """Test multiplying by zero."""
        assert multiply(5, 0) == 0
        assert multiply(0, 5) == 0
        assert multiply(0, 0) == 0


class TestDivision:
    """Tests for the divide() function."""

    def test_divide_positive_integers(self) -> None:
        """Test dividing two positive integers."""
        assert divide(20, 4) == 5.0
        assert divide(10, 2) == 5.0
        assert divide(7, 1) == 7.0

    def test_divide_with_negatives(self) -> None:
        """Test dividing with negative operands."""
        assert divide(-20, 4) == -5.0
        assert divide(20, -4) == -5.0
        assert divide(-20, -4) == 5.0

    def test_divide_floats(self) -> None:
        """Test dividing floating-point numbers."""
        assert divide(5.0, 2.0) == 2.5
        assert divide(3.0, 2.0) == 1.5
        assert divide(10.0, 4.0) == 2.5

    def test_divide_result_less_than_one(self) -> None:
        """Test division resulting in fraction less than 1."""
        assert divide(1.0, 2.0) == 0.5
        assert divide(1.0, 4.0) == 0.25
        assert divide(1.0, 3.0) == pytest.approx(0.333333, rel=1e-5)

    def test_divide_by_zero_raises_error(self) -> None:
        """Test that dividing by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(0, 0)


class TestEdgeCases:
    """Tests for edge cases and boundary conditions."""

    def test_large_numbers(self) -> None:
        """Test operations with large numbers."""
        assert add(1e10, 2e10) == 3e10
        assert subtract(1e10, 5e9) == 5e9
        assert multiply(1e5, 1e5) == 1e10
        assert divide(1e10, 1e5) == pytest.approx(1e5)

    def test_very_small_numbers(self) -> None:
        """Test operations with very small numbers."""
        assert add(1e-10, 2e-10) == pytest.approx(3e-10)
        assert multiply(1e-5, 1e-5) == pytest.approx(1e-10)

    def test_zero_operands(self) -> None:
        """Test operations involving zero."""
        assert add(0, 5) == 5
        assert add(5, 0) == 5
        assert add(0, 0) == 0
        assert subtract(5, 0) == 5
        assert subtract(0, 5) == -5
        assert multiply(0, 100) == 0
        assert multiply(100, 0) == 0
        assert divide(0, 5) == 0.0

    def test_negative_zero(self) -> None:
        """Test operations with negative zero (should be same as positive zero)."""
        assert add(-0.0, 5) == 5
        assert add(5, -0.0) == 5
        assert multiply(-0.0, 5) == 0.0

    def test_fractional_operations(self) -> None:
        """Test operations resulting in repeating decimals."""
        result = divide(1.0, 3.0)
        assert result == pytest.approx(0.333333, rel=1e-5)

        result = divide(2.0, 3.0)
        assert result == pytest.approx(0.666666, rel=1e-5)

    def test_precision_consistency(self) -> None:
        """Test that operations maintain precision consistency."""
        # Test that 0.1 + 0.2 is close to 0.3 (floating point precision)
        assert add(0.1, 0.2) == pytest.approx(0.3)

        # Test that multiple operations maintain consistency
        result = add(add(0.1, 0.1), 0.1)
        assert result == pytest.approx(0.3)
