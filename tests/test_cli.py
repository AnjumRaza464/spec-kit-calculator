"""Integration tests for CLI calculator.

Tests the full CLI workflow: input parsing, validation, calculation, result formatting.
"""

import pytest
from src.cli import calculate, parse_input, validate_operator


class TestParseInput:
    """Tests for parse_input() function."""

    def test_parse_valid_input_with_spaces(self) -> None:
        """Test parsing valid input with spaces."""
        result = parse_input("5 + 3")
        assert result == (5.0, "+", 3.0)

    def test_parse_valid_input_no_spaces(self) -> None:
        """Test parsing valid input without spaces."""
        result = parse_input("5+3")
        assert result == (5.0, "+", 3.0)

    def test_parse_valid_input_with_negatives(self) -> None:
        """Test parsing input with negative operands."""
        result = parse_input("-5 + 3")
        assert result == (-5.0, "+", 3.0)
        result = parse_input("10 - -4")
        assert result == (10.0, "-", -4.0)

    def test_parse_floating_point(self) -> None:
        """Test parsing floating-point numbers."""
        result = parse_input("2.5 * 4.0")
        assert result == (2.5, "*", 4.0)

    def test_parse_invalid_format_missing_operand(self) -> None:
        """Test that invalid format raises ValueError."""
        with pytest.raises(ValueError):
            parse_input("5 +")
        with pytest.raises(ValueError):
            parse_input("+ 5")

    def test_parse_invalid_format_non_numeric(self) -> None:
        """Test that non-numeric operands raise ValueError."""
        with pytest.raises(ValueError):
            parse_input("abc + 5")


class TestValidateOperator:
    """Tests for validate_operator() function."""

    def test_validate_valid_operators(self) -> None:
        """Test that valid operators return True."""
        assert validate_operator("+") is True
        assert validate_operator("-") is True
        assert validate_operator("*") is True
        assert validate_operator("/") is True

    def test_validate_invalid_operators(self) -> None:
        """Test that invalid operators return False."""
        assert validate_operator("%") is False
        assert validate_operator("^") is False
        assert validate_operator("//") is False
        assert validate_operator("**") is False


class TestCalculateCLI:
    """Integration tests for calculate() function."""

    def test_calculate_addition(self) -> None:
        """Test CLI calculator with addition."""
        result = calculate("5 + 3")
        assert result == "8"

    def test_calculate_subtraction(self) -> None:
        """Test CLI calculator with subtraction."""
        result = calculate("10 - 4")
        assert result == "6"

    def test_calculate_multiplication(self) -> None:
        """Test CLI calculator with multiplication."""
        result = calculate("7 * 6")
        assert result == "42"

    def test_calculate_division(self) -> None:
        """Test CLI calculator with division."""
        result = calculate("20 / 4")
        assert result == "5"

    def test_calculate_division_floating_result(self) -> None:
        """Test CLI calculator with division resulting in float."""
        result = calculate("5 / 2")
        assert result == "2.5"

    def test_calculate_with_negatives(self) -> None:
        """Test CLI calculator with negative operands."""
        result = calculate("-5 + 3")
        assert result == "-2"
        result = calculate("10 - -4")
        assert result == "14"

    def test_calculate_no_spaces(self) -> None:
        """Test CLI calculator without spaces in input."""
        result = calculate("5+3")
        assert result == "8"

    def test_calculate_invalid_operand_error(self) -> None:
        """Test CLI calculator with invalid operand."""
        result = calculate("abc + 5")
        assert result.startswith("Error:")

    def test_calculate_invalid_operator_error(self) -> None:
        """Test CLI calculator with invalid operator."""
        result = calculate("5 % 3")
        assert result.startswith("Error:")

    def test_calculate_invalid_format_error(self) -> None:
        """Test CLI calculator with invalid format."""
        result = calculate("5 +")
        assert result.startswith("Error:")


class TestDivisionByZero:
    """Tests for division by zero error handling (User Story 2)."""

    def test_calculate_divide_by_zero_error_message(self) -> None:
        """Test that dividing by zero returns an error message."""
        result = calculate("10 / 0")
        assert result == "Error: Cannot divide by zero"

    def test_calculate_divide_by_zero_with_negatives(self) -> None:
        """Test division by zero with negative numerator."""
        result = calculate("-10 / 0")
        assert result == "Error: Cannot divide by zero"

    def test_calculate_divide_zero_by_zero(self) -> None:
        """Test dividing zero by zero."""
        result = calculate("0 / 0")
        assert result == "Error: Cannot divide by zero"

    def test_calculate_after_error_recovers(self) -> None:
        """Test that calculator recovers after error."""
        # First call fails (division by zero)
        error_result = calculate("10 / 0")
        assert error_result.startswith("Error:")

        # Next call succeeds (different input)
        success_result = calculate("5 + 3")
        assert success_result == "8"


class TestFlexibleInputFormats:
    """Tests for flexible input format support (User Story 3)."""

    def test_parse_no_spaces(self) -> None:
        """Test parsing input with no spaces."""
        result = parse_input("5+3")
        assert result == (5.0, "+", 3.0)

    def test_parse_spaces_both_sides(self) -> None:
        """Test parsing input with spaces on both sides of operator."""
        result = parse_input("5 + 3")
        assert result == (5.0, "+", 3.0)

    def test_parse_spaces_left_only(self) -> None:
        """Test parsing input with space before operator only."""
        result = parse_input("5 +3")
        assert result == (5.0, "+", 3.0)

    def test_parse_spaces_right_only(self) -> None:
        """Test parsing input with space after operator only."""
        result = parse_input("5+ 3")
        assert result == (5.0, "+", 3.0)

    def test_parse_excessive_spaces(self) -> None:
        """Test parsing input with multiple spaces."""
        result = parse_input("  5   +   3  ")
        assert result == (5.0, "+", 3.0)

    def test_parse_tabs_and_spaces(self) -> None:
        """Test parsing input with tabs (treated as spaces by regex)."""
        result = parse_input("5\t+\t3")
        assert result == (5.0, "+", 3.0)

    def test_calculate_no_spaces(self) -> None:
        """Test CLI calculator with no spaces."""
        assert calculate("5+3") == "8"
        assert calculate("10-4") == "6"
        assert calculate("7*6") == "42"
        assert calculate("20/4") == "5"

    def test_calculate_spaces_both_sides(self) -> None:
        """Test CLI calculator with spaces on both sides."""
        assert calculate("5 + 3") == "8"
        assert calculate("10 - 4") == "6"
        assert calculate("7 * 6") == "42"
        assert calculate("20 / 4") == "5"

    def test_calculate_excessive_spaces(self) -> None:
        """Test CLI calculator with excessive spaces."""
        assert calculate("  5   +   3  ") == "8"
        assert calculate("  10  -  4  ") == "6"

    def test_calculate_spaces_with_negatives(self) -> None:
        """Test flexible spacing with negative numbers."""
        assert calculate("-5 + 3") == "-2"
        assert calculate("10 - -4") == "14"
        assert calculate("-5 * -2") == "10"

    def test_calculate_mixed_spacing(self) -> None:
        """Test various spacing combinations."""
        assert calculate("5+3") == "8"
        assert calculate("5 +3") == "8"
        assert calculate("5+ 3") == "8"
        assert calculate("5 + 3") == "8"
        assert calculate("5  +  3") == "8"
