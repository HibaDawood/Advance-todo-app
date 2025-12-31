# Data Model: CLI Todo Application

## Task Entity

The Task entity represents a single todo item in the system.

### Attributes

- **id** (int): Auto-incremented unique identifier for the task
- **title** (str): Required title of the task
- **description** (str, optional): Optional description of the task
- **status** (TaskStatus enum): Current status of the task (PENDING/COMPLETED)
- **priority** (TaskPriority enum): Priority level of the task (LOW/MEDIUM/HIGH)
- **created_at** (datetime): Timestamp when the task was created
- **updated_at** (datetime): Timestamp when the task was last updated

### Enum Definitions

#### TaskStatus
- PENDING: "Pending" - Task is not yet completed
- COMPLETED: "Completed" - Task has been completed

#### TaskPriority
- LOW: "low" - Low priority task
- MEDIUM: "medium" - Medium priority task
- HIGH: "high" - High priority task

## TaskList Entity

The TaskList represents a collection of Task entities with operations to manage them.

### Operations

- **add_task(task)**: Add a new task to the collection
- **get_task(task_id)**: Retrieve a specific task by ID
- **get_all_tasks()**: Retrieve all tasks in the collection
- **get_tasks_by_status(status)**: Retrieve tasks filtered by status
- **update_task(task_id, updated_task)**: Update an existing task
- **delete_task(task_id)**: Remove a task from the collection
- **clear_completed_tasks()**: Remove all completed tasks
- **search_tasks_by_title(title)**: Find tasks by title substring
- **sort_tasks(sort_by, reverse)**: Sort tasks by specified attribute

## Validation Rules

- **title**: Required field, cannot be empty or None
- **id**: Must be unique, auto-incremented
- **status**: Must be one of the TaskStatus enum values
- **priority**: Must be one of the TaskPriority enum values
- **timestamps**: Automatically set on creation and updates

## State Transitions

- **Status**: Can transition between PENDING and COMPLETED via mark_complete/mark_incomplete operations
- **Updated timestamp**: Updated whenever any field of the task changes