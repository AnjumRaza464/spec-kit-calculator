# Data Model: Basic CLI Calculator

**Date**: 2026-01-03
**Status**: Phase 1 complete

## Core Entities

### Operand
- **Description**: A numeric value (integer or floating-point) used in arithmetic operations
- **Type**: `float` (supports both integers and decimals)
- **Constraints**:
  - Must be a valid numeric value (no strings, None, or special types)
  - Can be positive, negative, or zero
  - No arbitrary size limits beyond Python's float precision
- **Validation**: Must parse from string input; non-numeric strings rejected with error message

### Operator
- **Description**: A symbol representing the arithmetic operation to perform
- **Type**: `str` (single character)
- **Valid Values**:
  - `+` (addition)
  - `-` (subtraction)
  - `*` (multiplication)
  - `/` (division)
- **Constraints**:
  - Must be exactly one of the 4 supported operators
  - Invalid operators rejected with error message
- **Validation**: Checked against whitelist of valid operators

### Result
- **Description**: The numeric outcome of applying an operation to two operands
- **Type**: `float` (unified type for all results)
- **Special Cases**:
  - Division by zero: Exception/error state (not a numeric result)
  - Floating-point precision: Standard Python float behavior (e.g., 0.1 + 0.2 ≠ 0.3 exactly)
- **Output Format**: Human-readable decimal representation (e.g., `8`, `2.5`, `0.333333...`)

## Operations & State Transitions

### Calculation Flow

```
INPUT (unparsed string)
  ↓
PARSE (extract two operands and operator)
  ↓ (invalid format)
  → ERROR_INVALID_FORMAT
  ↓ (valid parse)
VALIDATE (check operands are numeric, operator is supported)
  ↓ (invalid operands)
  → ERROR_INVALID_OPERAND
  ↓ (invalid operator)
  → ERROR_INVALID_OPERATOR
  ↓ (valid inputs)
CALCULATE (apply operation)
  ↓ (division by zero)
  → ERROR_DIVISION_BY_ZERO
  ↓ (success)
OUTPUT (formatted result)
```

### Operation Definitions

Each operation is a pure function: `op(a: float, b: float) -> float`

| Operation | Function | Formula | Edge Cases |
|-----------|----------|---------|-----------|
| Addition | `add(a, b)` | a + b | None (always valid) |
| Subtraction | `subtract(a, b)` | a - b | None (always valid) |
| Multiplication | `multiply(a, b)` | a * b | None (always valid) |
| Division | `divide(a, b)` | a / b | **b must not be 0** |

## Error States

| Error | Cause | Action |
|-------|-------|--------|
| `ERROR_INVALID_FORMAT` | Input cannot be parsed (e.g., missing operator, wrong format) | Display error message; exit with non-zero code |
| `ERROR_INVALID_OPERAND` | Operand is not a valid number (e.g., "abc") | Display error message; exit with non-zero code |
| `ERROR_INVALID_OPERATOR` | Operator not in {+, -, *, /} | Display error message; exit with non-zero code |
| `ERROR_DIVISION_BY_ZERO` | Attempted division by 0 | Display error message; exit with non-zero code |

## Type Signatures (Python)

```python
# Pure arithmetic operations (no side effects)
def add(a: float, b: float) -> float: ...
def subtract(a: float, b: float) -> float: ...
def multiply(a: float, b: float) -> float: ...
def divide(a: float, b: float) -> float:
    # Raises ValueError if b == 0
    ...

# Input parsing and validation
def parse_input(raw_input: str) -> tuple[float, str, float]:
    # Returns (operand1, operator, operand2)
    # Raises ValueError if format invalid
    ...

def validate_operator(op: str) -> bool:
    # Returns True if op in {'+', '-', '*', '/'}
    ...

# CLI interface
def calculate(raw_input: str) -> str:
    # Orchestrates parsing, validation, calculation
    # Returns formatted result string or error message
    ...
```

## Validation Rules

### Input Parsing
- Accept formats: `<num> <op> <num>`, `<num><op><num>`, with flexible spacing
- Extract operands (including negative signs) and operator
- Reject invalid formats (missing operands, multiple operators, etc.)

### Operand Validation
- Must be convertible to Python `float`
- Supports: integers (5, -3), decimals (5.5, -3.14), scientific notation (1e-3 if Python allows)

### Operator Validation
- Must be exactly one of: `+`, `-`, `*`, `/`
- Reject: `%`, `^`, `//`, any other character

### Division Safety
- Check divisor (second operand) is not 0.0
- If b == 0, raise specific error (not silent NaN or infinity)

## Assumptions

- Results are displayed as Python default float representation (may include scientific notation for very large/small numbers)
- No rounding or precision control (user gets raw float result)
- No caching or state persistence between invocations
- Each invocation is independent and stateless
