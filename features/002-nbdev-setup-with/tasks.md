# Tasks: nbdev Setup with Poetry Integration

**Input**: Design documents from `features/002-nbdev-setup-with/`
**Prerequisites**: plan.md (required), research.md, data-model.md, contracts/

## Execution Flow (main)
```
1. Load plan.md from feature directory
   → Extract: tech stack (Python 3.12+, Poetry, nbdev, Jupyter, pytest), structure (single project: src/, tests/)
2. Load optional design documents:
   → data-model.md: Extract entities (nbdev Configuration, Poetry Dependencies, Development Workflow) → config tasks
   → contracts/nbdev-setup.yaml: One contract → contract test task
   → research.md: Extract decisions (Poetry install, kernel setup, export config, testing integration) → setup tasks
   → quickstart.md: Extract scenarios (Environment Config, Dependency Resolution, Notebook Export, Edge Cases) → integration tests
3. Generate tasks by category:
   → Setup: dependencies, linting
   → Tests: contract tests, integration tests
   → Core: config files for entities
   → Integration: workflow connections
   → Polish: unit tests, docs
4. Apply task rules:
   → Different files = mark [P] for parallel
   → Same file = sequential (no [P])
   → Tests before implementation (TDD)
5. Number tasks sequentially (T001, T002...)
6. Generate dependency graph
7. Create parallel execution examples
8. Validate task completeness:
   → All contracts have tests? Yes
   → All entities have config tasks? Yes
   → All scenarios have tests? Yes
9. Return: SUCCESS (tasks ready for execution)
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Path Conventions
- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 3.1: Setup
- [x] T001 [P] Add nbdev, jupyter, ipykernel, pytest as dev dependencies in pyproject.toml using `poetry add --group dev nbdev jupyter ipykernel pytest`
- [x] T002 [P] Ensure linting is configured (ruff check .) - update pyproject.toml if needed for ruff
- [x] T003 [P] Create nbs/ directory for notebooks

## Phase 3.2: Tests First (TDD) ⚠️ MUST COMPLETE BEFORE 3.3
**CRITICAL: These tests MUST be written and MUST FAIL before ANY implementation**
- [x] T004 [P] Contract test for nbdev-setup.yaml schema validation in tests/contract/test_nbdev_setup.py (assert pyproject.toml, settings.ini, jupyter_kernels match schema)
- [x] T005 [P] Integration test for Environment Configuration scenario in tests/integration/test_nbdev_environment.py (check `poetry show nbdev` and kernel availability)
- [x] T006 [P] Integration test for Dependency Resolution scenario in tests/integration/test_nbdev_dependencies.py (check imports in Poetry env)
- [x] T007 [P] Integration test for Notebook Export scenario in tests/integration/test_nbdev_export.py (mock notebook export and verify src/ modules)
- [x] T008 [P] Integration test for Edge Cases (dependency conflict, version mismatch) in tests/integration/test_nbdev_edge_cases.py

## Phase 3.3: Core Implementation (ONLY after tests are failing)
- [x] T009 Sequential: Create nbdev Configuration in settings.ini (DEFAULT, build, test, docs, export sections per quickstart)
- [x] T010 Sequential: Update Poetry Dependencies in pyproject.toml (ensure dev deps include nbdev etc., lock versions)
- [x] T011 [P] Implement Development Workflow steps documentation in docs/nbdev_workflow.md (list steps: create notebook, export, test, build docs)

## Phase 3.4: Integration
- [x] T012 Connect workflow: Set up Jupyter kernel with `poetry run python -m ipykernel install --user --name=njuskalo-poetry --display-name "Njuskalo (Poetry)"`
- [x] T013 Integrate testing: Configure nbdev_test and pytest in settings.ini and run commands
- [x] T014 Workflow validation: Add script or test to run full cycle (export, test, docs)

## Phase 3.5: Polish
- [x] T015 [P] Unit tests for config validation in tests/unit/test_settings_validation.py (Pydantic models for settings.ini)
- [x] T016 [P] Performance checks for export/test commands (ensure <5s for small notebooks)
- [x] T017 [P] Update docs/ with nbdev quickstart instructions
- [x] T018 Run quickstart.md validation manually
- [x] T019 Clean up any temporary files and ensure reproducibility

## Dependencies
- Setup (T001-T003) before everything
- Tests (T004-T008) before implementation (T009-T014)
- T009 (settings.ini) before T012 (kernel, as it uses export config)
- T010 (pyproject.toml) before T005-T008 (deps resolution)
- Core (T009-T011) before Integration (T012-T014)
- Everything before Polish (T015-T019)

## Parallel Example
```
# Launch independent setup tasks:
Task: "Add dev dependencies in pyproject.toml" (T001)
Task: "Configure linting in pyproject.toml" (T002)
Task: "Create nbs/ directory" (T003)

# Launch contract and integration tests together (different files):
Task: "Contract test in tests/contract/test_nbdev_setup.py" (T004)
Task: "Environment test in tests/integration/test_nbdev_environment.py" (T005)
Task: "Dependencies test in tests/integration/test_nbdev_dependencies.py" (T006)
Task: "Export test in tests/integration/test_nbdev_export.py" (T007)
Task: "Edge cases test in tests/integration/test_nbdev_edge_cases.py" (T008)

# Polish tasks (independent):
Task: "Unit tests in tests/unit/test_settings_validation.py" (T015)
Task: "Performance checks" (T016)
Task: "Update docs/" (T017)
```

## Notes
- [P] tasks = different files, no dependencies (e.g., multiple test files)
- Verify tests fail before implementing configs
- Commit after each task
- Use Poetry shell for all nbdev/jupyter commands
- Avoid: vague tasks, same file conflicts (e.g., pyproject.toml updates sequential)
- Each task specific: e.g., exact sections for settings.ini from quickstart

## Task Generation Rules
*Applied during main() execution*

1. **From Contracts**:
   - nbdev-setup.yaml → contract test task [P] (T004)

2. **From Data Model**:
   - nbdev Configuration → settings.ini task [P] (T009)
   - Poetry Dependencies → pyproject.toml task [P] (T010)
   - Development Workflow → docs task [P] (T011)

3. **From User Stories** (Quickstart scenarios):
   - Environment Config → integration test [P] (T005)
   - Dependency Resolution → integration test [P] (T006)
   - Notebook Export → integration test [P] (T007)
   - Edge Cases → integration test [P] (T008)

4. **Ordering**:
   - Setup → Tests → Core Configs → Integration → Polish
   - Dependencies block parallel execution

## Validation Checklist
*GATE: Checked by main() before returning*

- [x] All contracts have corresponding tests
- [x] All entities have config tasks
- [x] All tests come before implementation
- [x] Parallel tasks truly independent
- [x] Each task specifies exact file path
- [x] Robustness tasks (error handling in edge cases) included
- [x] Data quality validation tasks added (config validation)
- [x] No task modifies same file as another [P] task