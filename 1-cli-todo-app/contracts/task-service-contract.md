# API Contracts: CLI Todo Application

## Overview

This document defines the contracts for the CLI Todo Application. Since this is a CLI application, the "API" refers to the interface between different components and the CLI commands.

## Task Service Contract

### add_task(title: str, description: str = None, priority: TaskPriority = MEDIUM) -> Task

**Purpose**: Add a new task to the system
**Input**: 
- title (required): Task title
- description (optional): Task description
- priority (optional): Task priority (default: MEDIUM)
**Output**: Task object with assigned ID and default status PENDING
**Errors**: 
- ValueError if title is empty

### get_task(task_id: int) -> Task

**Purpose**: Retrieve a specific task by ID
**Input**: task_id
**Output**: Task object or None if not found
**Errors**: None

### get_all_tasks() -> List[Task]

**Purpose**: Retrieve all tasks
**Input**: None
**Output**: List of all Task objects
**Errors**: None

### get_tasks_by_status(status: TaskStatus) -> List[Task]

**Purpose**: Retrieve tasks filtered by status
**Input**: status (PENDING or COMPLETED)
**Output**: List of Task objects with matching status
**Errors**: None

### update_task(task_id: int, title: str = None, description: str = None, priority: TaskPriority = None) -> Task

**Purpose**: Update an existing task
**Input**: 
- task_id
- title (optional)
- description (optional)
- priority (optional)
**Output**: Updated Task object or None if not found
**Errors**: None

### delete_task(task_id: int) -> bool

**Purpose**: Delete a task by ID
**Input**: task_id
**Output**: True if deleted, False if not found
**Errors**: None

### mark_task_complete(task_id: int) -> Task

**Purpose**: Mark a task as complete
**Input**: task_id
**Output**: Updated Task object or None if not found
**Errors**: None

### mark_task_incomplete(task_id: int) -> Task

**Purpose**: Mark a task as incomplete
**Input**: task_id
**Output**: Updated Task object or None if not found
**Errors**: None

### search_tasks_by_title(title: str) -> List[Task]

**Purpose**: Search tasks by title substring
**Input**: title substring
**Output**: List of matching Task objects
**Errors**: None

### sort_tasks(sort_by: str, reverse: bool = False) -> List[Task]

**Purpose**: Sort tasks by specified attribute
**Input**: 
- sort_by (priority, created_at, updated_at, title)
- reverse (optional, default: False)
**Output**: List of sorted Task objects
**Errors**: None

### clear_completed_tasks() -> int

**Purpose**: Remove all completed tasks
**Input**: None
**Output**: Number of tasks cleared
**Errors**: None

### get_statistics() -> dict

**Purpose**: Get task statistics
**Input**: None
**Output**: Dictionary with total, completed, and pending counts
**Errors**: None