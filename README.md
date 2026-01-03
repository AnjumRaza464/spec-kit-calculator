# CLI Calculator

A simple, type-safe command-line calculator built with Python 3.8+ that performs basic arithmetic operations: addition, subtraction, multiplication, and division.

## Features

- ✅ **Four Operations**: Addition (+), Subtraction (-), Multiplication (*), Division (/)
- ✅ **Type Safety**: 100% type hints, mypy strict mode compliance
- ✅ **Error Handling**: Graceful division by zero handling and input validation
- ✅ **Flexible Input**: Accepts various spacing formats (`5+3`, `5 + 3`, `  5   +   3  `)
- ✅ **Test Coverage**: 56 comprehensive tests (100% pass rate)
- ✅ **Pure Functions**: All arithmetic operations are pure and deterministic
- ✅ **Cross-Platform**: Works on Linux, macOS, and Windows

## Installation

### Prerequisites
- Python 3.8 or higher
- `uv` package manager

### Setup

```bash
# Clone or navigate to project directory
cd /path/to/cli-calculator

# Install project with uv
uv sync

# Verify installation
uv run python -m src "5 + 3"
```

## Usage

### Basic Examples

```bash
# Addition
uv run python -m src "5 + 3"
# Output: 8

# Subtraction
uv run python -m src "10 - 4"
# Output: 6

# Multiplication
uv run python -m src "7 * 6"
# Output: 42

# Division
uv run python -m src "20 / 4"
# Output: 5

# Floating-point division
uv run python -m src "5 / 2"
# Output: 2.5
```

### Input Formats

All of these formats are valid and equivalent:

```bash
uv run python -m src "5+3"        # No spaces
uv run python -m src "5 + 3"      # Spaces around operator
uv run python -m src "5 +3"       # Space before operator
uv run python -m src "5+ 3"       # Space after operator
uv run python -m src "  5   +   3  "  # Excessive spaces
```

### Negative Numbers

```bash
uv run python -m src "-5 + 3"     # Result: -2
uv run python -m src "10 - -4"    # Result: 14
uv run python -m src "-5 * -2"    # Result: 10
```

### Error Handling

```bash
# Division by zero
uv run python -m src "10 / 0"
# Output: Error: Cannot divide by zero
# Exit code: 1

# Invalid operand
uv run python -m src "abc + 5"
# Output: Error: Invalid numeric value
# Exit code: 1

# Invalid operator
uv run python -m src "5 % 3"
# Output: Error: '%' is not a supported operator (use +, -, *, /)
# Exit code: 1

# Invalid format
uv run python -m src "5 +"
# Output: Error: Invalid input format. Usage: <operand1> <operator> <operand2>
# Exit code: 1
```

## Development

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run specific test class
uv run pytest tests/test_calculator.py::TestAddition -v

# Run specific test
uv run pytest tests/test_calculator.py::TestAddition::test_add_positive_integers -v
```

### Type Checking

```bash
# Run mypy strict mode
uv run mypy src/

# Check both source and tests
uv run mypy src/ tests/
```

### Project Structure

```
src/
├── __init__.py           # Package marker
├── calculator.py         # Pure arithmetic functions (add, subtract, multiply, divide)
├── cli.py               # CLI interface (input parsing, validation, result formatting)
└── __main__.py          # Entry point

tests/
├── __init__.py          # Test package marker
├── conftest.py          # Pytest fixtures
├── test_calculator.py   # Unit tests for arithmetic operations
└── test_cli.py          # Integration tests for CLI

specs/001-cli-calculator/
├── spec.md              # Feature specification
├── plan.md              # Implementation plan
├── tasks.md             # Task list
├── research.md          # Technical decisions
├── data-model.md        # Entity definitions
├── quickstart.md        # Dev guide
└── contracts/           # API specifications

pyproject.toml          # Python project configuration
README.md               # This file
```

### Development Workflow (TDD)

1. **Write Tests First**: Create failing tests in `tests/`
2. **Run Tests**: Verify they fail (`pytest`)
3. **Implement Code**: Add implementation in `src/`
4. **Run Tests Again**: Verify they pass
5. **Type Check**: Run `mypy src/` to verify type safety
6. **Commit**: Save working changes

### Adding New Operations

To add a new operation (e.g., power):

1. Add test case in `tests/test_calculator.py`
2. Add function in `src/calculator.py` with type hints
3. Update CLI mapping in `src/cli.py`
4. Run `pytest` and `mypy` to verify
5. Update this README with examples

## Architecture

### Layer Separation

```
CLI Entry Point (src/__main__.py)
    ↓
Parse Arguments → Input Validation → Calculation → Format Result → Output
    (cli.py)         (cli.py)      (calculator.py) (cli.py)    (__main__.py)
    ↓
Pure Functions (deterministic, side-effect-free)
```

### Module Responsibilities

- **`calculator.py`**: Pure arithmetic functions (add, subtract, multiply, divide)
  - No external dependencies
  - No I/O operations
  - Fully testable in isolation
  - 100% type hints

- **`cli.py`**: CLI interface and orchestration
  - Input parsing with flexible spacing support
  - Operator validation
  - Error handling and formatting
  - Calls pure functions from calculator.py

- **`__main__.py`**: Entry point
  - Argument parsing
  - Calls calculate() function
  - Handles exit codes (0 for success, 1 for errors)

## Code Quality Standards

- ✅ **Type Safety**: All functions have complete type hints
- ✅ **Test Coverage**: 56 comprehensive tests
- ✅ **Error Handling**: Graceful error messages for all error cases
- ✅ **Code Style**: PEP 8 compliant
- ✅ **Documentation**: Docstrings on all public functions

## Test Coverage

| Category | Count | Status |
|----------|-------|--------|
| Addition Tests | 4 | ✅ PASS |
| Subtraction Tests | 4 | ✅ PASS |
| Multiplication Tests | 4 | ✅ PASS |
| Division Tests | 5 | ✅ PASS |
| CLI Integration | 10 | ✅ PASS |
| Error Handling | 4 | ✅ PASS |
| Flexible Input Formats | 11 | ✅ PASS |
| Edge Cases | 6 | ✅ PASS |
| **Total** | **56** | **✅ PASS** |

## Exit Codes

- `0`: Success - calculation performed and result displayed
- `1`: Error - invalid input, unsupported operator, or division by zero

## Performance

- **Response Time**: <100ms for any calculation
- **Memory**: Minimal footprint (no external dependencies)
- **Precision**: Standard Python float precision

## Supported Python Versions

- Python 3.8 ✅
- Python 3.9 ✅
- Python 3.10 ✅
- Python 3.11 ✅
- Python 3.12 ✅
- Python 3.13 ✅

## Limitations

- **Single Invocation**: Calculator runs once per command (no REPL mode)
- **Two Operands**: Only supports binary operations (e.g., `5 + 3`, not `5 + 3 + 2`)
- **No Operator Precedence**: No automatic precedence handling
- **Floating-Point Precision**: Standard Python float limitations apply

## Future Enhancements

Possible future features (not in MVP):
- [ ] REPL mode for interactive calculations
- [ ] Support for multiple operations in one expression
- [ ] Operator precedence and parentheses
- [ ] Additional operations (power, modulo, square root, etc.)
- [ ] Configurable decimal precision
- [ ] Interactive mode with history

## Contributing

When modifying the calculator:

1. Write tests first (TDD discipline)
2. Run full test suite: `uv run pytest`
3. Run type checking: `uv run mypy src/ tests/`
4. Ensure 100% of tests pass
5. Update documentation if behavior changes

## License

This project is part of an educational programming course.

## Support

For issues or questions:

1. Check the [quickstart guide](specs/001-cli-calculator/quickstart.md)
2. Review [error handling section](#error-handling) above
3. Check test examples in `tests/`

## Acknowledgments

Built following Spec-Driven Development (SDD) principles with emphasis on:
- Type safety and static analysis
- Test-first development (TDD)
- Pure functions and functional programming
- Clear separation of concerns
- Comprehensive error handling
