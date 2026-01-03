# Phase 0 Research: Basic CLI Calculator

**Date**: 2026-01-03
**Status**: COMPLETE (no NEEDS CLARIFICATION markers in spec)

## Research Summary

This project is a straightforward CLI calculator with no technical unknowns or ambiguities. The specification is complete and all design decisions are clear from the constitution and feature spec.

### Technical Decisions

#### 1. Language and Python Version
- **Decision**: Python 3.8+
- **Rationale**: Constitution specifies Python 3.8+. This is the minimum version for standard library support needed (argparse, typing).
- **Alternatives considered**: Python 3.9+ (not required; 3.8 is stable and widely available)
- **Impact**: Ensures broad compatibility across development environments

#### 2. Dependencies
- **Decision**: Standard library only (sys, argparse, typing)
- **Rationale**: Calculator logic is simple arithmetic; no external libraries needed. Constitution principle III emphasizes dependency clarity.
- **Alternatives considered**: Third-party parsing libraries (not needed; argparse is sufficient)
- **Impact**: Zero external dependencies = zero security concerns, fast startup, minimal installation footprint

#### 3. Testing Framework
- **Decision**: pytest
- **Rationale**: Constitution specifies pytest. Standard choice for Python; excellent discovery and fixture support.
- **Alternatives considered**: unittest (works, but pytest is simpler)
- **Impact**: TDD workflow enabled; fixtures available for test utilities

#### 4. Type Checking
- **Decision**: mypy strict mode
- **Rationale**: Constitution principle I (Type Safety NON-NEGOTIABLE) requires full type hints and mypy passing.
- **Alternatives considered**: pyright, pytype (all are valid; mypy is standard and well-integrated)
- **Impact**: All code must have complete type annotations; early error detection

#### 5. Project Structure
- **Decision**: Single src/ directory with calculator.py, cli.py, __main__.py
- **Rationale**: Simple, focused scope. Constitution principle V (YAGNI) discourages over-engineering.
- **Alternatives considered**: Separate services/ directories (unnecessary complexity)
- **Impact**: Minimal file structure; easy to navigate and maintain

### Design Principles Confirmed

| Principle | Application |
|-----------|------------|
| **Type Safety** | All functions will have full type annotations (parameters, return values) |
| **Test-First** | Tests written before implementation; TDD cycle enforced |
| **Dependency Clarity** | No external dependencies; stdlib only |
| **Pure Functions** | Core arithmetic operations are pure; CLI I/O is separate |
| **Simple Code** | Single module; no plugins, config, or extensibility |

## Conclusion

All unknowns resolved. Design is ready for Phase 1 (data model and API contracts).
