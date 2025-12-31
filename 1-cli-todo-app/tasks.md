# Task List: CLI Todo Application

## 1. Setup Project Structure
- **Description**: Create all required folders and files for the project.
- **Inputs**: None
- **Output**: Project structure:
  - /src/app.py
  - /src/core/models.py
  - /src/core/storage.py
  - /src/services/task_service.py
  - /src/cli/menu.py
  - /specs-history
  - README.md
  - QWEN.md
  - Constitution.md
- **Dependencies**: None
- **Success**: All folders/files created
- **Status**: [X]

## 2. Define Task Model
- **Description**: Implement Task class with id, title, description, status, priority, created_at, updated_at
- **Inputs**: title (string), description (string), priority (enum)
- **Output**: Task object with validation
- **Dependencies**: Project structure
- **Success**: Task object can be created and validated
- **Status**: [X]

## 3. Implement In-Memory Storage
- **Description**: Create storage for tasks in memory
- **Inputs**: Task objects
- **Output**: Methods to add, update, delete, retrieve, list tasks
- **Dependencies**: Task Model
- **Success**: Tasks can be stored/retrieved by ID
- **Status**: [X]

## 4. Add Task Functionality
- **Description**: Add new task with validation
- **Inputs**: title, description, priority
- **Output**: Task added with unique ID and default Pending status
- **Dependencies**: Task Model, Storage
- **Success**: Task stored and success message displayed
- **Error Conditions**: Empty title, invalid priority
- **Status**: [X]

## 5. View Tasks Functionality
- **Description**: Display all tasks in tabular format
- **Inputs**: Filter option (all/pending/completed)
- **Output**: Task list with ID, title, description, status, priority, created_at
- **Dependencies**: Storage
- **Success**: Tasks displayed correctly
- **Error Conditions**: No tasks present
- **Status**: [X]

## 6. Update Task Functionality
- **Description**: Update task fields (title, description, priority)
- **Inputs**: task ID, updated fields
- **Output**: Task updated
- **Dependencies**: Storage
- **Success**: Task updated message shown
- **Error Conditions**: Invalid ID, invalid priority
- **Status**: [X]

## 7. Delete Task Functionality
- **Description**: Delete task by ID
- **Inputs**: task ID
- **Output**: Task removed
- **Dependencies**: Storage
- **Success**: Task deleted message shown
- **Error Conditions**: Invalid ID
- **Status**: [X]

## 8. Mark Task Complete / Incomplete
- **Description**: Toggle task status
- **Inputs**: task ID
- **Output**: Task status updated
- **Dependencies**: Storage
- **Success**: Status updated message shown
- **Error Conditions**: Invalid ID
- **Status**: [X]

## 9. Search Task by Title
- **Description**: Search for tasks containing specific keywords
- **Inputs**: search string
- **Output**: List of matching tasks
- **Dependencies**: Storage
- **Success**: Matching tasks displayed
- **Error Conditions**: No matches found
- **Status**: [X]

## 10. Sort Tasks
- **Description**: Sort tasks by priority or creation date
- **Inputs**: sort field (priority / created_at)
- **Output**: Sorted task list
- **Dependencies**: Storage
- **Success**: Tasks displayed in sorted order
- **Error Conditions**: Invalid sort field
- **Status**: [X]

## 11. Clear Completed Tasks
- **Description**: Remove all completed tasks
- **Inputs**: None
- **Output**: Completed tasks removed
- **Dependencies**: Storage
- **Success**: Number of cleared tasks displayed
- **Error Conditions**: No completed tasks
- **Status**: [X]

## 12. Statistics
- **Description**: Show total, completed, pending tasks
- **Inputs**: None
- **Output**: Statistics table
- **Dependencies**: Storage
- **Success**: Stats displayed correctly
- **Status**: [X]

## 13. CLI Menu Implementation
- **Description**: Create user-friendly CLI menu and connect to all features
- **Inputs**: User menu selection
- **Output**: Trigger corresponding task functionality
- **Dependencies**: All features
- **Success**: Menu works, input handled, messages displayed
- **Error Conditions**: Invalid input handled gracefully
- **Status**: [X]