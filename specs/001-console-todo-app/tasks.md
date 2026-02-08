---

description: "Task list for console-based todo application implementation"
---

# Tasks: Console-Based Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/
- [X] T002 [P] Create directory structure: src/models/, src/services/, src/cli/
- [X] T003 Create main.py entry point file in src/main.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create TodoItem data model in src/models/todo_item.py
- [X] T005 Create TodoService with in-memory storage in src/services/todo_service.py
- [X] T006 Create CLI interface base structure in src/cli/cli_interface.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Todo Item (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items with a required title and optional description

**Independent Test**: Can be fully tested by running the application, entering the add command, providing a title and description, and verifying that the item appears in the list of todos.

### Implementation for User Story 1

- [X] T007 [P] [US1] Implement TodoItem constructor with validation in src/models/todo_item.py
- [X] T008 [US1] Implement add_todo method in TodoService in src/services/todo_service.py
- [X] T009 [US1] Implement add command handler in CLI interface in src/cli/cli_interface.py
- [X] T010 [US1] Connect add command to service layer in src/main.py
- [X] T011 [US1] Add input validation for add command in src/cli/cli_interface.py
- [X] T012 [US1] Add error handling for invalid inputs in src/cli/cli_interface.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Todo Items (Priority: P2)

**Goal**: Allow users to view all their todo items with ID, title, description, and completion status

**Independent Test**: Can be fully tested by adding some todo items and then using the view command to display all items with their details.

### Implementation for User Story 2

- [X] T013 [P] [US2] Implement get_all_todos method in TodoService in src/services/todo_service.py
- [X] T014 [US2] Implement list command handler in CLI interface in src/cli/cli_interface.py
- [X] T015 [US2] Connect list command to service layer in src/main.py
- [X] T016 [US2] Format output for list command in src/cli/cli_interface.py
- [X] T017 [US2] Handle empty list case in src/cli/cli_interface.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Todo Item (Priority: P3)

**Goal**: Allow users to update existing todo items' details (title, description)

**Independent Test**: Can be fully tested by adding a todo item, using the update command to modify its details, and verifying the changes are reflected when viewing the item.

### Implementation for User Story 3

- [X] T018 [P] [US3] Implement update_todo method in TodoService in src/services/todo_service.py
- [X] T019 [US3] Implement update command handler in CLI interface in src/cli/cli_interface.py
- [X] T020 [US3] Connect update command to service layer in src/main.py
- [X] T021 [US3] Add validation for update command in src/cli/cli_interface.py
- [X] T022 [US3] Add error handling for non-existent items in src/cli/cli_interface.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Mark Todo as Complete (Priority: P3)

**Goal**: Allow users to mark todo items as complete or incomplete

**Independent Test**: Can be fully tested by adding a todo item, marking it as complete, and verifying the status change when viewing the list.

### Implementation for User Story 4

- [X] T023 [P] [US4] Implement toggle_completion method in TodoService in src/services/todo_service.py
- [X] T024 [US4] Implement complete command handler in CLI interface in src/cli/cli_interface.py
- [X] T025 [US4] Connect complete command to service layer in src/main.py
- [X] T026 [US4] Add validation for complete command in src/cli/cli_interface.py
- [X] T027 [US4] Add error handling for non-existent items in src/cli/cli_interface.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Todo Item (Priority: P4)

**Goal**: Allow users to delete existing todo items

**Independent Test**: Can be fully tested by adding a todo item, deleting it, and verifying it no longer appears in the list.

### Implementation for User Story 5

- [X] T028 [P] [US5] Implement delete_todo method in TodoService in src/services/todo_service.py
- [X] T029 [US5] Implement delete command handler in CLI interface in src/cli/cli_interface.py
- [X] T030 [US5] Connect delete command to service layer in src/main.py
- [X] T031 [US5] Add validation for delete command in src/cli/cli_interface.py
- [X] T032 [US5] Add error handling for non-existent items in src/cli/cli_interface.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T033 [P] Implement graceful exit functionality in src/main.py
- [X] T034 [P] Improve error messaging consistency across all commands in src/cli/cli_interface.py
- [X] T035 [P] Add comprehensive input validation for all commands in src/cli/cli_interface.py
- [X] T036 [P] Add help command to show available commands in src/cli/cli_interface.py
- [X] T037 [P] Implement command parsing with proper argument handling in src/cli/cli_interface.py
- [X] T038 [P] Add type hints to all modules for better code clarity
- [X] T039 [P] Add docstrings to all classes and methods
- [X] T040 [P] Run quickstart.md validation to ensure all commands work as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 5 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Implement TodoItem constructor with validation in src/models/todo_item.py"
Task: "Implement add_todo method in TodoService in src/services/todo_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence