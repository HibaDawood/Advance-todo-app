# The Evolution of TODO - Phase 1 (CLI Based Todo System)

A Python 3.13+ CLI-based todo application with full CRUD functionality and additional features.

## Features

- **Add Tasks**: Create new tasks with title, description, and priority
- **View Tasks**: Display all tasks or filter by status (completed/pending)
- **Update Tasks**: Modify existing task details
- **Delete Tasks**: Remove tasks by ID
- **Mark Complete/Incomplete**: Toggle task status
- **Search Tasks**: Find tasks by title
- **Sort Tasks**: Organize tasks by priority, creation time, or title
- **Clear Completed**: Remove all completed tasks at once
- **Statistics**: View task counts and progress

## Requirements

- Python 3.13+

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Run the application with Python:

```bash
python -m src.app
```

## Usage

The application provides a menu-driven interface:

```
========================================
       TODO CLI APPLICATION
========================================
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete / Incomplete
6. Search Tasks
7. Sort Tasks
8. Clear Completed Tasks
9. View Statistics
0. Exit
========================================
```

### Adding a Task

When adding a task, you'll be prompted for:
- Title (required)
- Description (optional)
- Priority (low, medium, or high; default is medium)

### Viewing Tasks

You can view:
- All tasks
- Only completed tasks
- Only pending tasks

Tasks are displayed in a tabular format showing ID, Title, Status, Priority, and Creation Time.

### Updating a Task

To update a task, you'll need:
- The task ID
- Optionally, new title, description, or priority

### Deleting a Task

Provide the task ID to delete a specific task.

### Marking Tasks Complete/Incomplete

Toggle the status of a task by providing its ID.

### Searching Tasks

Find tasks by entering a search term that matches part of the task title.

### Sorting Tasks

Sort tasks by:
- Priority
- Creation time
- Title

With options for ascending or descending order.

### Clearing Completed Tasks

Remove all completed tasks with a single command.

### Statistics

View summary statistics including:
- Total tasks
- Completed tasks
- Pending tasks

## Project Structure

```
/src
    app.py                     -> Main CLI entry file
    /core
        models.py              -> Task model class
        storage.py             -> In-memory storage logic
    /services
        task_service.py        -> Business logic
    /cli
        menu.py                -> CLI menu + user interaction
/specs-history                 -> Spec files history
README.md
QWEN.md
```

## Architecture

The application follows clean architecture principles:

- **Models**: Define the data structures (Task)
- **Storage**: Handle data persistence (InMemoryStorage)
- **Services**: Implement business logic (TaskService)
- **CLI**: Handle user interface (CLIMenu)
- **App**: Orchestrate the components (app.py)

## Specifications

Detailed specifications for each feature can be found in the `specs-history` directory.

## License

This project is open source and available under the MIT License.