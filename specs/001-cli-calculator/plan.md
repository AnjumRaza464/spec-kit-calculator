# Implementation Plan: Basic CLI Calculator

**Branch**: `001-cli-calculator` | **Date**: 2026-01-03 | **Spec**: [specs/001-cli-calculator/spec.md](spec.md)
**Input**: Feature specification from `/specs/001-cli-calculator/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implement a command-line calculator that performs addition, subtraction, multiplication, and division on two operands. The calculator will accept flexible input formats, validate inputs, handle edge cases (division by zero, invalid operators), and return results with full type safety and comprehensive test coverage. Single Python module with pure functions for each operation, CLI argument parsing, and input validation.

## Technical Context

**Language/Version**: Python 3.8+
**Primary Dependencies**: Standard library only (sys, argparse for parsing; no external dependencies)
**Storage**: N/A (stateless CLI)
**Testing**: pytest (per constitution.md)
**Target Platform**: Cross-platform CLI (Linux, macOS, Windows)
**Project Type**: Single Python module (CLI)
**Performance Goals**: Instant response (<100ms) for any calculation
**Constraints**: Single-invocation execution model; no persistent state
**Scale/Scope**: Small, focused feature: 2 operands, 4 operations, ~100 LOC for core logic + tests

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status | Rationale |
|-----------|-------------|--------|-----------|
| **I. Type Safety (NON-NEGOTIABLE)** | All code MUST include complete type hints; mypy MUST pass | ✅ PASS | All functions will have full type annotations for parameters and return values. mypy will be run in CI/test phase. |
| **II. Test-First (NON-NEGOTIABLE)** | TDD cycle enforced; all operations covered by unit tests | ✅ PASS | Tasks will be structured as: write test specs → implement tests → write code. All 4 operations + edge cases covered. |
| **III. Dependency Clarity** | Use `uv` for dependency management; dev/runtime separation | ✅ PASS | No external dependencies needed (stdlib only). `uv` configuration will declare test dependencies separately. |
| **IV. Pure Functions** | Operations are pure (deterministic, no side effects) | ✅ PASS | Core arithmetic operations will be pure functions; only CLI I/O has side effects (parsing, printing results). |
| **V. Simple, Maintainable Code** | YAGNI enforced; no premature abstraction | ✅ PASS | Single module with straightforward functions; no configuration, plugins, or extensibility features. |

**Gate Status**: ✅ ALL GATES PASS - No constitution violations detected.

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── calculator.py         # Main module: arithmetic operations (pure functions)
├── cli.py               # CLI interface: argument parsing, I/O
└── __main__.py          # Entry point

tests/
├── test_calculator.py   # Unit tests for arithmetic operations
└── test_cli.py          # Integration tests for CLI interface

pyproject.toml          # uv project config
```

**Structure Decision**: Single Python module approach. Minimal file structure reflects simplicity principle:
- `calculator.py`: Pure arithmetic functions (add, subtract, multiply, divide) with type hints
- `cli.py`: CLI argument parsing and input validation
- `__main__.py`: Entry point for CLI invocation
- Tests mirror source structure; use pytest for test discovery and execution
