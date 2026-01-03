# Python Calculator Constitution

## Core Principles

### I. Type Safety (NON-NEGOTIABLE)
All Python code MUST include complete type hints for function parameters and return values. Type checking with `mypy` (or equivalent) MUST pass without errors. Rationale: Type hints improve code clarity, enable early error detection, and facilitate maintainability in a dynamically-typed language.

### II. Test-First Development (NON-NEGOTIABLE)
Tests are written before implementation. TDD cycle strictly enforced: specification → test cases → user approval → test execution (red phase) → implementation (green phase) → refactoring. All calculator operations and edge cases MUST be covered by unit tests.

### III. Dependency Clarity
All dependencies are declared and managed via `uv`. No implicit or undocumented external libraries. Dev dependencies strictly separated from runtime dependencies. Rationale: Ensures reproducible builds and clear visibility into the project's dependency footprint.

### IV. Pure Functions
Calculator operations SHOULD be pure functions (deterministic, no side effects) where possible. Operations MUST produce consistent results given identical inputs. Rationale: Pure functions are testable, composable, and easier to reason about.

### V. Simple, Maintainable Code
YAGNI principle enforced: do not add features, configuration, or abstraction for hypothetical future needs. Prefer straightforward implementation over premature generalization. Code complexity MUST be justified.

## Technical Standards

**Language**: Python 3.8+
**Package Manager**: `uv`
**Type Checking**: Full coverage with `mypy` (or strict type checking tool)
**Testing Framework**: pytest (or standard library unittest)
**Code Style**: PEP 8 compliance; use ruff or similar linter if needed

## Development Workflow

1. **Specification First**: Feature requirements documented before implementation
2. **Test-Driven Implementation**: Write tests, get approval, then implement
3. **Type Safety Verification**: All code typed and passing static analysis
4. **Minimal Viable Changes**: Implement exactly what is required; no refactoring or cleanup of unrelated code

## Governance

All work MUST comply with the Core Principles (marked NON-NEGOTIABLE). Code reviews verify type completeness and test coverage. Amendments to this constitution require documentation of the rationale and impact analysis. The constitution supersedes all other practices and guidelines.

**Version**: 1.0.0 | **Ratified**: 2026-01-03 | **Last Amended**: 2026-01-03
