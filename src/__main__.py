"""Entry point for CLI calculator.

Usage: python -m src "<operand1> <operator> <operand2>"
Example: python -m src "5 + 3"
"""

import sys
from src.cli import calculate


def main() -> int:
    """Main entry point for the calculator CLI.

    Returns:
        0 on success, 1 on error
    """
    if len(sys.argv) != 2:
        print("Usage: python -m src \"<operand1> <operator> <operand2>\"")
        print("Example: python -m src \"5 + 3\"")
        return 1

    raw_input = sys.argv[1]
    result = calculate(raw_input)

    # Check if result is an error message (starts with "Error:")
    if result.startswith("Error:"):
        print(result, file=sys.stderr)
        return 1

    # Success - print result and exit with 0
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
