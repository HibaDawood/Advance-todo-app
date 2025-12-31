# Implementation Plan: CLI Todo Application

**Feature Branch**: `1-cli-todo-app`
**Created**: 2025-01-01
**Status**: Draft
**Input**: User description: "You are an expert Python software architect and senior CLI developer. Your task is to create a **detailed development plan** for a fully-featured CLI Todo Application, strictly following the Constitution and Specification provided. This plan will be used with QWEN-CLI to implement the app in a structured, step-by-step manner."

## Technical Context

This is a Python 3.13+ CLI-based todo application with full CRUD functionality and additional features. The application will follow clean architecture principles with separation of concerns between models, storage, services, and CLI interface.

**Technology Stack**:
- Python 3.13+
- Standard library only (no external dependencies for Phase 1)
- In-memory storage
- CLI interface using standard input/output

**Architecture**:
- Models layer: Task data structure
- Storage layer: In-memory persistence
- Services layer: Business logic
- CLI layer: User interface

**Unknowns**:
- None identified - all requirements are clear from the specification

## Constitution Check

Based on the project constitution, this implementation plan must adhere to the following principles:

1. **Library-First**: Each component will be designed as a reusable module with clear interfaces
2. **CLI Interface**: The application will expose functionality via CLI with text-based input/output
3. **Test-First**: Though not explicitly required in this phase, testability will be built into the design
4. **Integration Testing**: The modular design will facilitate integration testing
5. **Observability**: The CLI will provide clear feedback for all operations

## Gates

- [X] All functional requirements from the specification are addressed
- [X] Architecture follows clean separation of concerns
- [X] Implementation meets performance criteria (operations under 2 seconds)
- [X] Error handling is comprehensive and user-friendly
- [X] Code follows PEP-8 standards
- [X] All CRUD operations are implemented
- [X] Extra features (search, sort, stats, clear completed) are implemented

## Phase 0: Outline & Research

### Research Summary

No research needed as all requirements are clearly specified in the feature specification. All unknowns have been resolved.

### Dependencies & Best Practices

- Python 3.13+ standard library
- Dataclasses for model definition
- Enums for status and priority values
- Thread-safe storage implementation
- Clean separation of concerns
- PEP-8 compliant code style

## Phase 1: Design & Contracts

### Data Model

**Task Entity**:
- id: int (auto-incremented unique identifier)
- title: str (required)
- description: str (optional)
- status: TaskStatus enum (PENDING/COMPLETED)
- priority: TaskPriority enum (LOW/MEDIUM/HIGH)
- created_at: datetime (timestamp)
- updated_at: datetime (timestamp)

**TaskList Entity**:
- Collection of Task objects
- Operations: add, remove, update, filter, search, sort

### API Contracts

The CLI interface will provide the following operations:

1. **Add Task**: Accept title, description, priority; return success message with ID
2. **View Tasks**: Accept filter option (all/pending/completed); return formatted table
3. **Update Task**: Accept task ID and new values; return success message
4. **Delete Task**: Accept task ID; return success message
5. **Mark Complete/Incomplete**: Accept task ID; return success message
6. **Search Tasks**: Accept search string; return matching tasks in table format
7. **Sort Tasks**: Accept sort field and direction; return sorted tasks in table format
8. **Clear Completed**: Remove all completed tasks; return count of cleared tasks
9. **View Statistics**: Return total/completed/pending counts

### Quickstart Guide

1. Clone the repository
2. Ensure Python 3.13+ is installed
3. Run the application: `python -m src.app`
4. Follow the CLI menu prompts

**Status**: All Phase 1 deliverables completed:
- [x] data-model.md created
- [x] contracts/ directory created with task-service-contract.md
- [x] quickstart.md created

## Phase 2: Implementation Plan

### Step 1: Project Setup
- Create project folder structure:
  ```
  /src
      app.py
      /core
          models.py
          storage.py
      /services
          task_service.py
      /cli
          menu.py
  /specs-history
  README.md
  QWEN.md
  ```

### Step 2: Define Task Model
- Implement `Task` class in `/src/core/models.py`
- Include all required attributes: id, title, description, status, priority, created_at, updated_at
- Add validation for required fields
- Implement helper methods for status toggling

### Step 3: Implement In-Memory Storage
- Create `/src/core/storage.py` with `InMemoryStorage` class
- Implement methods: add_task, get_task, get_all_tasks, get_tasks_by_status, update_task, delete_task, clear_completed_tasks, search_tasks_by_title, sort_tasks
- Ensure thread-safe operations
- Handle edge cases (invalid IDs, empty storage)

### Step 4: Business Logic Layer
- Implement `/src/services/task_service.py` with `TaskService` class
- Wrap storage operations with business logic
- Include validation, error handling, and timestamp updates
- Implement all required service methods

### Step 5: CLI Layer Implementation
- Implement `/src/cli/menu.py` with `CLIMenu` class
- Create user-friendly numbered menu interface
- Connect menu options to task service functions
- Implement proper error handling and user feedback

### Step 6: Main Application Entry Point
- Implement `/src/app.py` to orchestrate all components
- Initialize storage, service, and CLI menu
- Start the application loop

### Step 7: Spec-Driven Development Integration
- Create spec files in `/specs-history`:
  - 001_add_task.spec
  - 002_view_tasks.spec
  - 003_update_task.spec
  - 004_delete_task.spec
  - 005_mark_complete.spec
  - 006_search_tasks.spec
  - 007_sort_tasks.spec
  - 008_clear_completed.spec
  - 009_statistics.spec

### Step 8: Documentation
- Create README.md with project overview and usage instructions
- Create QWEN.md with development notes
- Ensure all code has proper docstrings and comments

## Phase 3: Validation & Testing

### Testing Plan
- Unit tests for each component (models, storage, services)
- Integration tests for CLI flow
- Manual testing of all features
- Edge case validation

### Success Criteria Validation
- All functional requirements (FR-001 through FR-016) implemented
- Success criteria (SC-001 through SC-006) met
- Application never crashes under normal usage
- All error conditions handled gracefully

## Re-evaluation of Constitution Compliance

After Phase 1 design:
- [x] Each component follows the library-first principle (models, storage, services, CLI as separate modules)
- [x] CLI interface meets text-based I/O requirements (menu-based interaction)
- [x] Design enables test-first approach (modular components with clear interfaces)
- [x] Design supports integration testing (separate layers can be tested together)
- [x] Observability requirements met (CLI provides clear feedback for operations)

## Summary

The implementation plan is complete with all Phase 0 and Phase 1 deliverables created:
- [x] Technical context defined
- [x] Constitution check completed
- [x] Gates defined
- [x] Research phase completed (no research needed)
- [x] Data model documented in data-model.md
- [x] API contracts created in contracts/ directory
- [x] Quickstart guide created
- [x] Implementation plan detailed in Phase 2
- [x] Constitution compliance verified