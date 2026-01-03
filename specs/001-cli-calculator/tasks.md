---
description: "Task list for CLI Calculator implementation"
---

# Tasks: Basic CLI Calculator

**Input**: Design documents from `/specs/001-cli-calculator/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli-interface.md

**Tests**: Test tasks are REQUIRED per constitution.md (Test-First Development NON-NEGOTIABLE). Tests are written first, allowed to fail, then implementation follows.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single Python project**: `src/`, `tests/` at repository root
- Paths shown below assume single project structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure: src/, tests/ directories with __init__.py files
- [x] T002 Initialize pyproject.toml with Python 3.8+ and uv configuration
- [x] T003 [P] Configure pytest in pyproject.toml with test discovery settings
- [x] T004 [P] Configure mypy in pyproject.toml for strict type checking
- [x] T005 Create src/__init__.py to make src a package

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create src/calculator.py with function stubs and type hints for: add, subtract, multiply, divide (all raising NotImplementedError)
- [x] T007 Create src/cli.py with function stubs and type hints for: parse_input, validate_operator, calculate (all raising NotImplementedError)
- [x] T008 Create src/__main__.py entry point that imports and calls main CLI orchestrator (raises NotImplementedError)
- [x] T009 [P] Create tests/__init__.py and tests/conftest.py for pytest configuration
- [x] T010 [P] Create test fixtures in tests/conftest.py (e.g., sample operands, operators)
- [x] T011 Run pytest to confirm test discovery works and all tests currently fail (expected - TDD)
- [x] T012 Run mypy to confirm type checking works and all stubs pass type checking

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Perform Basic Arithmetic Operations (Priority: P1) 🎯 MVP

**Goal**: Implement core arithmetic operations (add, subtract, multiply, divide) that return mathematically correct results

**Independent Test**: User Story 1 works independently. Can invoke: `python -m src.calculator "5 + 3"` and get `8`. All four operations work correctly.

### Tests for User Story 1 (REQUIRED - TDD)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T013 [P] [US1] Unit test for addition in tests/test_calculator.py: test_add_positive_integers, test_add_with_negatives, test_add_floats
- [x] T014 [P] [US1] Unit test for subtraction in tests/test_calculator.py: test_subtract_positive_integers, test_subtract_with_negatives, test_subtract_floats
- [x] T015 [P] [US1] Unit test for multiplication in tests/test_calculator.py: test_multiply_positive_integers, test_multiply_with_negatives, test_multiply_floats, test_multiply_by_zero
- [x] T016 [P] [US1] Unit test for division in tests/test_calculator.py: test_divide_positive_integers, test_divide_with_negatives, test_divide_floats, test_divide_result_less_than_one
- [x] T017 [P] [US1] Integration test for CLI arithmetic in tests/test_cli.py: test_cli_add, test_cli_subtract, test_cli_multiply, test_cli_divide (all with valid input)
- [x] T018 [US1] Run pytest to confirm all US1 tests FAIL (red phase - expected)

### Implementation for User Story 1

- [x] T019 [P] [US1] Implement add(a: float, b: float) -> float in src/calculator.py
- [x] T020 [P] [US1] Implement subtract(a: float, b: float) -> float in src/calculator.py
- [x] T021 [P] [US1] Implement multiply(a: float, b: float) -> float in src/calculator.py
- [x] T022 [P] [US1] Implement divide(a: float, b: float) -> float in src/calculator.py (without division by zero check yet - will be in US2)
- [x] T023 [US1] Implement parse_input(raw_input: str) -> tuple[float, str, float] in src/cli.py to extract operands and operator from input (basic parsing, no flexible spacing yet)
- [x] T024 [US1] Implement validate_operator(operator: str) -> bool in src/cli.py to check if operator is in {'+', '-', '*', '/'}
- [x] T025 [US1] Implement calculate(raw_input: str) -> str in src/cli.py to orchestrate parsing → validation → calculation → result formatting
- [x] T026 [US1] Implement src/__main__.py to call calculate() and print result to stdout, exit with code 0 on success
- [x] T027 [US1] Run pytest to confirm all US1 tests PASS (green phase)
- [x] T028 [US1] Run mypy src/ to confirm all type hints are correct and mypy passes
- [x] T029 [US1] Manually test: `python -m src.calculator "5 + 3"` returns `8` and exits with code 0

**Checkpoint**: User Story 1 is fully functional and independently testable. All operations work. Can stop here for MVP.

---

## Phase 4: User Story 2 - Handle Division by Zero (Priority: P2)

**Goal**: Gracefully handle division by zero with a meaningful error message and prevent application crash

**Independent Test**: Can invoke `python -m src.calculator "10 / 0"` and get error message "Error: Cannot divide by zero" with exit code 1. Calculator remains functional for next operations.

### Tests for User Story 2 (REQUIRED - TDD)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T030 [P] [US2] Unit test for division by zero in tests/test_calculator.py: test_divide_by_zero_raises_ValueError
- [x] T031 [P] [US2] Integration test for CLI division by zero error in tests/test_cli.py: test_cli_divide_by_zero_error_message, test_cli_divide_by_zero_exit_code
- [x] T032 [US2] Run pytest to confirm all US2 tests FAIL (red phase - expected)

### Implementation for User Story 2

- [x] T033 [US2] Update divide(a: float, b: float) in src/calculator.py to raise ValueError if b == 0.0 with message "Cannot divide by zero"
- [x] T034 [US2] Update calculate(raw_input: str) in src/cli.py to catch ValueError from divide() and return formatted error message "Error: Cannot divide by zero"
- [x] T035 [US2] Update src/__main__.py to check for error messages from calculate(); if error, print to stderr (or stdout as specified), exit with code 1
- [x] T036 [US2] Run pytest to confirm all US2 tests PASS (green phase)
- [x] T037 [US2] Run mypy src/ to confirm type changes are correct
- [x] T038 [US2] Manually test: `python -m src.calculator "10 / 0"` returns error message and exits with code 1

**Checkpoint**: User Stories 1 AND 2 are fully functional. Division by zero is safely handled. Error messages display correctly.

---

## Phase 5: User Story 3 - Support Multiple Input Formats (Priority: P3)

**Goal**: Accept input with flexible spacing (no spaces, spaces around operator, excessive spaces) and correctly parse all variations

**Independent Test**: All of these work identically and return `8`: `"5+3"`, `"5 + 3"`, `"  5   +   3  "`, `"5 + 3"`. Works independently of other stories.

### Tests for User Story 3 (REQUIRED - TDD)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T039 [P] [US3] Unit test for flexible input parsing in tests/test_calculator.py: test_parse_input_no_spaces, test_parse_input_spaces_around_operator, test_parse_input_excessive_spaces, test_parse_input_space_before_only, test_parse_input_space_after_only
- [x] T040 [P] [US3] Integration test for flexible CLI input in tests/test_cli.py: test_cli_no_spaces, test_cli_spaces_both_sides, test_cli_spaces_one_side, test_cli_excessive_spaces
- [x] T041 [US3] Run pytest to confirm all US3 tests FAIL (red phase - expected)

### Implementation for User Story 3

- [x] T042 [US3] Update parse_input(raw_input: str) in src/cli.py to handle flexible spacing: strip leading/trailing whitespace, split intelligently around operator (support spaces anywhere)
- [x] T043 [US3] Update parse_input() to correctly identify operator even when surrounded by spaces, e.g., "5 + 3" and "5+3" both parse to (5.0, '+', 3.0)
- [x] T044 [US3] Update parse_input() to support negative operands with flexible spacing, e.g., "-5 + 3" parses to (-5.0, '+', 3.0)
- [x] T045 [US3] Run pytest to confirm all US3 tests PASS (green phase)
- [x] T046 [US3] Run mypy src/ to confirm parsing logic has correct type hints
- [x] T047 [US3] Manually test multiple input formats work: `"5+3"`, `"5 + 3"`, `"  5   +   3  "` all return `8`

**Checkpoint**: All user stories are fully functional and independently testable. Calculator accepts flexible input formats.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements and validations that affect multiple user stories

- [x] T048 [P] Add comprehensive error handling for invalid operands (non-numeric values) in src/cli.py: test_cli_invalid_operand_error_message
- [x] T049 [P] Add comprehensive error handling for invalid operators (unsupported symbols) in src/cli.py: test_cli_invalid_operator_error_message
- [x] T050 [P] Add comprehensive error handling for invalid input format (missing operands, malformed input) in src/cli.py: test_cli_invalid_format_error_message
- [x] T051 [P] [P] Create tests/test_calculator.py with negative number tests (e.g., -5 + 3, 10 - -4) for all four operations
- [x] T052 [P] Create tests/test_calculator.py with floating-point edge cases (e.g., 0.1 + 0.2, division resulting in repeating decimal)
- [x] T053 Create comprehensive integration tests in tests/test_cli.py: test_cli_end_to_end for all operations with various inputs
- [x] T054 [P] Create README.md with usage examples, setup instructions, and how to run tests and type checking
- [x] T055 [P] Document edge cases and error messages in docs/ (or README.md)
- [x] T056 Run full test suite: pytest tests/ to ensure all 50+ tests pass
- [x] T057 Run type checking: mypy src/ to ensure strict type compliance (zero errors)
- [x] T058 Validate quickstart.md examples work: test each code snippet in quickstart.md
- [x] T059 Code review: Check all functions have type hints, all tests are meaningful, no unused code
- [x] T060 Manual acceptance testing: Verify all user story acceptance scenarios from spec.md work correctly

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Phase 6)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1 - Arithmetic)**: Can start after Foundational (Phase 2) - No dependencies on other stories
  - This is the MVP - can deploy after this story is complete
- **User Story 2 (P2 - Division by zero)**: Can start after Foundational (Phase 2) - Independent from US1 (builds on divide function)
  - Can run in parallel with US1 by different developer, but depends on divide() from US1
- **User Story 3 (P3 - Flexible input)**: Can start after Foundational (Phase 2) - Independent from US1 and US2 (only affects parse_input)
  - Can run in parallel with US1 and US2, but depends on parse_input() from US1

### Within Each User Story

- Tests MUST be written and FAIL before implementation (TDD discipline)
- Implementation follows test writing
- Story complete before moving to next priority
- Verify mypy passes after each story

### Parallel Opportunities

- **Phase 1 Setup**: All [P] tasks can run in parallel (different files)
  - T003, T004 are independent
- **Phase 2 Foundational**: All [P] tasks can run in parallel
  - T009, T010 are independent
- **Phase 3 User Story 1 Tests**: All [P] tasks can run in parallel
  - T013, T014, T015, T016, T017 test different operations (different test files, no dependencies)
- **Phase 3 User Story 1 Implementation**: All [P] tasks can run in parallel
  - T019, T020, T021, T022 implement different functions independently
- **Phase 4, 5**: Follow same pattern - tests first [P] then implementation [P]
- **Different user stories**: Can be worked on in parallel by different developers AFTER foundational phase completes
  - Developer A: US1 (T013-T029)
  - Developer B: US2 (T030-T038) - requires some US1 code first
  - Developer C: US3 (T039-T047) - requires some US1 code first

---

## Parallel Example: User Story 1 (MVP Track)

### Tests Phase (All can run simultaneously):
```bash
# All these create tests; they should all FAIL before any implementation
pytest tests/test_calculator.py::test_add_positive_integers  # FAIL
pytest tests/test_calculator.py::test_subtract_positive_integers  # FAIL
pytest tests/test_calculator.py::test_multiply_positive_integers  # FAIL
pytest tests/test_calculator.py::test_divide_positive_integers  # FAIL
pytest tests/test_cli.py::test_cli_add  # FAIL
```

### Implementation Phase (All can run simultaneously):
```bash
# All implement different functions
Developer 1: Implement add() in src/calculator.py
Developer 2: Implement subtract() in src/calculator.py
Developer 3: Implement multiply() in src/calculator.py
Developer 4: Implement divide() in src/calculator.py
Developer 5: Implement parse_input() in src/cli.py

# Then serially (dependencies):
Developer 6: Implement validate_operator() in src/cli.py
Developer 7: Implement calculate() in src/cli.py (depends on parse_input + validate_operator)
Developer 8: Implement __main__.py (depends on calculate)

# Tests all pass:
pytest tests/  # All US1 tests PASS
mypy src/  # All type checks PASS
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

For fastest path to working calculator:

1. Complete Phase 1: Setup (T001-T005)
2. Complete Phase 2: Foundational (T006-T012)
3. Complete Phase 3: User Story 1 (T013-T029)
4. **STOP and VALIDATE**: Run `python -m src.calculator "5 + 3"` - should return `8`
5. Deploy/demo if satisfied

**Minimum viable time**: ~2-3 hours for one developer

### Incremental Delivery (All User Stories)

Building on MVP:

1. Phases 1-2: Foundation (Setup + Stubs)
2. Phase 3: User Story 1 → Test independently → Deploy (MVP!)
3. Phase 4: User Story 2 → Test independently → Deploy (Add error handling)
4. Phase 5: User Story 3 → Test independently → Deploy (Add flexible input)
5. Phase 6: Polish (Comprehensive testing, docs, edge cases)

Each story adds value without breaking previous stories

### Parallel Team Strategy (3+ developers)

With multiple developers:

1. **Team completes Phases 1-2 together** (Setup + Foundational stubs) - ~30 min
2. **Once Foundational is done, split up** (each story can proceed in parallel):
   - Developer A: Phase 3 (User Story 1 - core arithmetic)
   - Developer B: Phase 4 (User Story 2 - error handling)
   - Developer C: Phase 5 (User Story 3 - flexible input)
3. **Phase 6**: Team together for Polish, integration testing, validation

Stories complete and integrate independently without merge conflicts (different files)

---

## Acceptance Criteria per Story

### User Story 1 Complete When:
- ✅ All US1 tests pass (T018 result: PASS)
- ✅ mypy passes (T028 result: PASS)
- ✅ `python -m src.calculator "5 + 3"` returns `8` and exits with 0
- ✅ All four operations (add, subtract, multiply, divide) work correctly
- ✅ Can be deployed independently as MVP

### User Story 2 Complete When:
- ✅ All US2 tests pass (T032 result: PASS)
- ✅ mypy passes (T037 result: PASS)
- ✅ `python -m src.calculator "10 / 0"` shows error and exits with 1
- ✅ Error message is clear and helpful
- ✅ Does not break any US1 functionality

### User Story 3 Complete When:
- ✅ All US3 tests pass (T041 result: PASS)
- ✅ mypy passes (T046 result: PASS)
- ✅ All input formats work: `"5+3"`, `"5 + 3"`, `"  5   +   3  "` all return same result
- ✅ Does not break any US1 or US2 functionality

---

## Constitution Compliance Checklist

All tasks MUST meet these requirements (from Python Calculator Constitution):

- [ ] **Type Safety (NON-NEGOTIABLE)**: All functions have complete type hints (parameters + return)
  - Verification task: T028, T037, T046, T057 (mypy passes)
- [ ] **Test-First (NON-NEGOTIABLE)**: Tests written before implementation, allowed to fail, then code implements
  - Verification tasks: T018 (FAIL), T019-T022 (implement), T027 (PASS)
  - Verification tasks: T032 (FAIL), T033-T035 (implement), T036 (PASS)
  - Verification tasks: T041 (FAIL), T042-T044 (implement), T045 (PASS)
- [ ] **Dependency Clarity**: Dependencies via `uv` managed, stdlib only
  - Verification: T002 (pyproject.toml configured)
- [ ] **Pure Functions**: Core operations are pure, deterministic
  - Verification: Tests like test_add_positive_integers verify determinism
- [ ] **Simple Code**: No over-engineering, YAGNI principle
  - Verification: T059 (code review - no unused code, straightforward implementation)

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks within same phase
- [Story] label maps task to specific user story (US1, US2, US3) for traceability
- **TDD Discipline**: Each story's tests MUST be written first (red), allowed to fail, then implementation (green)
- Each user story should be independently completable and testable - can stop at any checkpoint
- Commit after each story phase is complete
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story hard dependencies that break independence
- All code must pass mypy strict type checking before committing
- All tests must pass before committing
