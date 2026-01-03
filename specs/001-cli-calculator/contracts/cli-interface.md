# CLI Interface Contract: Calculator

**Date**: 2026-01-03
**Version**: 1.0.0
**Feature**: Basic CLI Calculator

## Command Specification

### Invocation

```
python -m src.calculator "<operand1> <operator> <operand2>"
```

### Input Parameters

| Parameter | Type | Description | Example |
|-----------|------|-------------|---------|
| `operand1` | float | First numeric operand | `5`, `-3.14`, `1e-2` |
| `operator` | string | Arithmetic operator | `+`, `-`, `*`, `/` |
| `operand2` | float | Second numeric operand | `3`, `-0.5`, `2` |

### Input Formats Accepted

All of the following formats are valid:

```
"5 + 3"          # Spaces around operator
"5+3"            # No spaces
"5 +3"           # Space before operator only
"5+ 3"           # Space after operator only
"  5   +   3  "  # Excessive whitespace
"-5 + 3"         # Negative first operand
"5 - -3"         # Negative second operand
"1.5 * 2.5"      # Floating-point operands
```

## Response Format

### Success Response

**Output**: Single line to stdout
```
<result>
```

**Exit Code**: `0`

**Examples**:
```
$ python -m src.calculator "5 + 3"
8

$ python -m src.calculator "5 / 2"
2.5

$ python -m src.calculator "-5 + 3"
-2
```

### Error Response

**Output**: Error message to stderr (or stdout as appropriate)
```
Error: <error description>
```

**Exit Code**: `1` (non-zero indicates failure)

**Valid Error Messages**:

| Error Condition | Message Format |
|-----------------|----------------|
| Invalid format | `Error: Invalid input format. Usage: <operand1> <operator> <operand2>` |
| Invalid operand | `Error: '<value>' is not a valid number` |
| Invalid operator | `Error: '<operator>' is not a supported operator (use +, -, *, /)` |
| Division by zero | `Error: Cannot divide by zero` |

**Examples**:
```
$ python -m src.calculator "abc + 5"
Error: 'abc' is not a valid number

$ python -m src.calculator "5 % 3"
Error: '%' is not a supported operator (use +, -, *, /)

$ python -m src.calculator "10 / 0"
Error: Cannot divide by zero

$ python -m src.calculator "5 +"
Error: Invalid input format. Usage: <operand1> <operator> <operand2>
```

## Function Signatures (Python API)

### Core Operations Module (`src.calculator`)

```python
from typing import Union

def add(a: float, b: float) -> float:
    """Add two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        Sum of a and b

    Raises:
        None (always succeeds)
    """
    ...

def subtract(a: float, b: float) -> float:
    """Subtract two numbers.

    Args:
        a: First operand (minuend)
        b: Second operand (subtrahend)

    Returns:
        Difference a - b

    Raises:
        None (always succeeds)
    """
    ...

def multiply(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        Product of a and b

    Raises:
        None (always succeeds)
    """
    ...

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
    ...
```

### CLI Module (`src.cli`)

```python
def parse_input(raw_input: str) -> tuple[float, str, float]:
    """Parse CLI input into operands and operator.

    Args:
        raw_input: Raw input string from command line

    Returns:
        Tuple of (operand1: float, operator: str, operand2: float)

    Raises:
        ValueError: If format is invalid or operands are not numeric
    """
    ...

def validate_operator(operator: str) -> bool:
    """Check if operator is supported.

    Args:
        operator: The operator string

    Returns:
        True if operator in {'+', '-', '*', '/'}, False otherwise
    """
    ...

def calculate(raw_input: str) -> str:
    """Orchestrate parsing, validation, and calculation.

    Args:
        raw_input: Raw input string from CLI

    Returns:
        Formatted result string or error message

    Raises:
        None (all errors handled and returned as strings)
    """
    ...
```

## Validation Rules

### Operand Validation

| Rule | Details |
|------|---------|
| Numeric | Must be convertible to Python `float` |
| Signs | Can be positive, negative, or zero |
| Format | Integers, decimals, scientific notation accepted |
| Limits | Standard Python float range (no arbitrary limits) |

### Operator Validation

| Rule | Details |
|------|---------|
| Valid operators | `+`, `-`, `*`, `/` only |
| Format | Single character |
| Whitespace | Can have spaces around operator |

### Input Format Validation

| Rule | Details |
|------|---------|
| Operand count | Exactly 2 operands required |
| Operator count | Exactly 1 operator required |
| Separator | Operator separates operands; spaces flexible |
| Ambiguity | `-5 + 3` is valid (first `-` is sign, `+` is operator) |

## State and Side Effects

- **Stateless**: Each invocation is independent; no persistent state
- **Deterministic**: Same input always produces same output
- **No side effects**: No files modified, no network calls, no state changes
- **Single invocation**: Calculator runs once per command; no REPL or multi-operation mode

## Error Handling Strategy

1. **Parsing errors** (malformed input): Caught early; clear error message
2. **Validation errors** (invalid operands/operator): Caught before calculation; clear error message
3. **Calculation errors** (division by zero): Caught during calculation; specific error message
4. **Unexpected errors**: Handled gracefully; exit with error status

All errors result in:
- Clear, user-friendly message to stdout/stderr
- Non-zero exit code (exit status 1)
- Immediate termination (no partial results)

## Testing Specification

### Unit Tests (calculator.py)
- Each operation tested independently
- Edge cases: division by zero, negative operands, large numbers, precision
- Test coverage: 100% of arithmetic functions

### Integration Tests (cli.py)
- End-to-end invocations
- Input format variations: spaces, no spaces, excessive spaces
- Error cases: invalid format, invalid operands, invalid operators
- Output format verification

### Manual Testing
- Verify results with standard calculator
- Check error messages match specification
- Verify exit codes (0 for success, 1 for errors)
