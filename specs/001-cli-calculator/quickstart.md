# Quick Start Guide: CLI Calculator

**Date**: 2026-01-03
**Feature**: Basic CLI Calculator (001-cli-calculator)

## Project Setup

### Prerequisites
- Python 3.8 or higher
- `uv` package manager (installation: `pip install uv`)

### Initial Setup

```bash
# Clone or navigate to project directory
cd /path/to/project

# Install project (creates virtual environment)
uv sync

# Verify setup
uv run pytest --version
uv run python -m src.calculator --help
```

## Running the Calculator

### Basic Usage

```bash
# Single invocation with flexible input formats
uv run python -m src.calculator "5 + 3"          # Returns: 8
uv run python -m src.calculator "10-4"            # Returns: 6
uv run python -m src.calculator "7*6"             # Returns: 42
uv run python -m src.calculator "20 / 4"          # Returns: 5.0

# Negative numbers
uv run python -m src.calculator "-5 + 3"         # Returns: -2
uv run python -m src.calculator "10 - -4"        # Returns: 14

# Floating-point results
uv run python -m src.calculator "5 / 2"          # Returns: 2.5
```

### Error Handling

```bash
# Invalid operand
uv run python -m src.calculator "abc + 5"
# Output: Error: 'abc' is not a valid number

# Invalid operator
uv run python -m src.calculator "5 % 3"
# Output: Error: '%' is not a supported operator (use +, -, *, /)

# Division by zero
uv run python -m src.calculator "10 / 0"
# Output: Error: Cannot divide by zero

# Invalid format
uv run python -m src.calculator "5 + "
# Output: Error: Invalid input format
```

## Development Workflow

### Project Structure

```
src/
├── calculator.py      # Pure arithmetic operations
├── cli.py            # CLI argument parsing and validation
└── __main__.py       # Entry point

tests/
├── test_calculator.py # Unit tests for arithmetic
└── test_cli.py       # Integration tests for CLI

pyproject.toml        # Project configuration
```

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run specific test file
uv run pytest tests/test_calculator.py

# Run specific test
uv run pytest tests/test_calculator.py::test_add -v
```

### Type Checking

```bash
# Run mypy for type safety
uv run mypy src/
```

### Development Loop (TDD)

1. Write test cases in `tests/test_*.py`
2. Run tests to see failures (red phase)
3. Implement functions in `src/`
4. Run tests again (green phase)
5. Refactor if needed

Example:
```bash
# 1. Write test (already fails)
uv run pytest tests/test_calculator.py::test_divide -v

# 2. Implement function in src/calculator.py

# 3. Run tests again (now passes)
uv run pytest tests/test_calculator.py::test_divide -v

# 4. Check types
uv run mypy src/
```

## Key Files and Their Purposes

### Source Code

**`src/calculator.py`**
- Pure arithmetic functions (add, subtract, multiply, divide)
- Full type hints: `def add(a: float, b: float) -> float:`
- No side effects; deterministic results
- Raises specific exceptions for invalid operations (e.g., division by zero)

**`src/cli.py`**
- Parse command-line arguments
- Validate input format and operands
- Map operator strings to functions
- Handle and display errors
- Format and output results

**`src/__main__.py`**
- Entry point: `python -m src`
- Calls CLI orchestrator
- Exit with appropriate status codes

### Tests

**`tests/test_calculator.py`**
- Unit tests for each arithmetic operation
- Edge cases: division by zero, negative numbers, floating-point precision
- Test coverage: 100% of calculator functions

**`tests/test_cli.py`**
- Integration tests: end-to-end CLI invocations
- Input validation tests: invalid formats, invalid operands, invalid operators
- Output format tests: verify result display
- Error message tests: verify proper error handling

## Architecture

### Layer Separation

```
┌─────────────────────────────────────┐
│         CLI Interface               │
│   (input parsing, output display)   │
│  (handles user-facing I/O errors)   │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│    Pure Arithmetic Functions        │
│   (add, subtract, multiply, divide) │
│  (no side effects, fully testable)  │
└─────────────────────────────────────┘
```

### Design Decisions

1. **Pure Functions**: Core math operations are pure (no side effects, deterministic)
2. **Input Validation**: Separate from arithmetic; all errors caught before calculation
3. **Type Safety**: All functions have complete type hints; mypy validates
4. **Test-First**: Tests written before implementation; TDD discipline enforced
5. **No Dependencies**: Uses only Python standard library; minimal installation

## Common Development Tasks

### Adding a New Operation
1. Add operation to spec (if needed)
2. Write tests for the operation in `test_calculator.py`
3. Implement function in `calculator.py` with full type hints
4. Update CLI mapping in `cli.py`
5. Update integration tests in `test_cli.py`
6. Run full test suite and mypy

### Debugging a Test Failure
```bash
# Run with full traceback
uv run pytest tests/test_cli.py::test_name -vv -s

# Run with pdb breakpoint
# Add `import pdb; pdb.set_trace()` in test or source
uv run pytest tests/ -vv -s
```

### Checking Code Quality
```bash
# Type checking
uv run mypy src/

# Run all tests
uv run pytest tests/

# Summary
uv run pytest tests/ --tb=short -q
```

## Troubleshooting

### Import Errors
```
ModuleNotFoundError: No module named 'src'
→ Ensure you're running from project root with `uv run python -m`
```

### Test Discovery Issues
```
No tests collected
→ Ensure test files are in tests/ directory
→ Ensure filenames start with test_
→ Ensure functions start with test_
```

### Type Checking Failures
```
error: Argument 1 to "add" has incompatible type "str"; expected "float"
→ Check function signature has complete type hints
→ Ensure callers pass correct types
```

## Next Steps

1. Run `/sp.tasks` to generate the task list
2. Follow TDD workflow: red → green → refactor
3. Commit working changes regularly
4. Run full test suite before commits
