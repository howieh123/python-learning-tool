# Tasks: Create a Jupyter Based Notebook Learning Tool

**Input**: Design documents from `/specs/001-create-a-jupyter/`
**Prerequisites**: plan.md (required), research.md, data-model.md, contracts/

## Execution Flow (main)
```
1. Load plan.md from feature directory
   → If not found: ERROR "No implementation plan found"
   → Extract: tech stack, libraries, structure
2. Load optional design documents:
   → data-model.md: Extract entities → model tasks
   → contracts/: Each file → contract test task
   → research.md: Extract decisions → setup tasks
3. Generate tasks by category:
   → Setup: project init, dependencies, linting
   → Tests: contract tests, integration tests
   → Core: models, services, CLI commands
   → Integration: DB, middleware, logging
   → Polish: unit tests, performance, docs
4. Apply task rules:
   → Different files = mark [P] for parallel
   → Same file = sequential (no [P])
   → Tests before implementation (TDD)
5. Number tasks sequentially (T001, T002...)
6. Generate dependency graph
7. Create parallel execution examples
8. Validate task completeness:
   → All contracts have tests?
   → All entities have models?
   → All endpoints implemented?
9. Return: SUCCESS (tasks ready for execution)
```

## Format: `[ID] [P?] Description`
- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Path Conventions
- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 3.1: Setup
- [x] T001 Create project structure per implementation plan in src/ and tests/ directories
- [x] T002 Initialize Python project with Jupyter Notebook dependencies in requirements.txt
- [x] T003 [P] Configure linting and formatting tools (flake8, black) in pyproject.toml

## Phase 3.2: Tests First (TDD) ⚠️ MUST COMPLETE BEFORE 3.3
**CRITICAL: These tests MUST be written and MUST FAIL before ANY implementation**
- [x] T004 [P] Contract test POST /api/cells/execute in tests/contract/test_execute_cell.py
- [x] T005 [P] Contract test POST /api/progress/save in tests/contract/test_save_progress.py
- [x] T006 [P] Integration test code execution in tests/integration/test_code_execution.py
- [x] T007 [P] Integration test progress tracking in tests/integration/test_progress_tracking.py

## Phase 3.3: Core Implementation (ONLY after tests are failing)
- [x] T008 [P] Lesson model in src/models/lesson.py
- [x] T009 [P] Exercise model in src/models/exercise.py
- [x] T010 [P] UserProgress model in src/models/user_progress.py
- [x] T011 [P] NotebookCell model in src/models/notebook_cell.py
- [x] T012 [P] LessonService in src/services/lesson_service.py
- [x] T013 [P] ExerciseService in src/services/exercise_service.py
- [x] T014 [P] ProgressService in src/services/progress_service.py
- [x] T015 [P] NotebookService in src/services/notebook_service.py
- [x] T016 POST /api/cells/execute endpoint in src/api/cells.py
- [x] T017 POST /api/progress/save endpoint in src/api/progress.py
- [x] T018 Input validation for code execution in src/validation/code_validation.py
- [x] T019 Error handling and beginner-friendly error messages in src/utils/error_handler.py

## Phase 3.4: Integration
- [x] T020 Connect models to local file storage in src/storage/file_storage.py
- [x] T021 Integrate with Jupyter Notebook server in src/integration/jupyter_integration.py
- [x] T022 Request/response logging in src/utils/logging.py
- [x] T023 Implement lesson navigation interface in src/ui/lesson_navigator.py

## Phase 3.5: Polish
- [x] T024 [P] Unit tests for validation in tests/unit/test_code_validation.py
- [x] T025 [P] Unit tests for error handling in tests/unit/test_error_handler.py
- [x] T026 [P] Update API documentation in docs/api.md
- [x] T027 [P] Create user guide based on quickstart.md in docs/user_guide.md
- [x] T028 Performance tests for code execution (<1 second)
- [x] T029 Remove duplication and refactor code
- [x] T030 Run manual-testing.md and verify quickstart guide

## Dependencies
- Tests (T004-T007) before implementation (T008-T019)
- Model tasks (T008-T011) before service tasks (T012-T015)
- Service tasks (T012-T015) before endpoint tasks (T016-T017)
- Core implementation (T008-T019) before integration (T020-T023)
- Integration (T020-T023) before polish (T024-T030)

## Parallel Example
```
# Launch T004-T007 together:
Task: "Contract test POST /api/cells/execute in tests/contract/test_execute_cell.py"
Task: "Contract test POST /api/progress/save in tests/contract/test_save_progress.py"
Task: "Integration test code execution in tests/integration/test_code_execution.py"
Task: "Integration test progress tracking in tests/integration/test_progress_tracking.py"

# Launch T008-T011 together:
Task: "Lesson model in src/models/lesson.py"
Task: "Exercise model in src/models/exercise.py"
Task: "UserProgress model in src/models/user_progress.py"
Task: "NotebookCell model in src/models/notebook_cell.py"

# Launch T012-T015 together:
Task: "LessonService in src/services/lesson_service.py"
Task: "ExerciseService in src/services/exercise_service.py"
Task: "ProgressService in src/services/progress_service.py"
Task: "NotebookService in src/services/notebook_service.py"

# Launch T024-T027 together:
Task: "Unit tests for validation in tests/unit/test_code_validation.py"
Task: "Unit tests for error handling in tests/unit/test_error_handler.py"
Task: "Update API documentation in docs/api.md"
Task: "Create user guide based on quickstart.md in docs/user_guide.md"
```

## Notes
- [P] tasks = different files, no dependencies
- Verify tests fail before implementing
- Commit after each task
- Avoid: vague tasks, same file conflicts

## Task Generation Rules
*Applied during main() execution*

1. **From Contracts**:
   - Each contract file → contract test task [P]
   - Each endpoint → implementation task
   
2. **From Data Model**:
   - Each entity → model creation task [P]
   - Relationships → service layer tasks
   
3. **From User Stories**:
   - Each story → integration test [P]
   - Quickstart scenarios → validation tasks

4. **Ordering**:
   - Setup → Tests → Models → Services → Endpoints → Polish
   - Dependencies block parallel execution

## Validation Checklist
*GATE: Checked by main() before returning*

- [x] All contracts have corresponding tests
- [x] All entities have model tasks
- [x] All tests come before implementation
- [x] Parallel tasks truly independent
- [x] Each task specifies exact file path
- [x] No task modifies same file as another [P] task