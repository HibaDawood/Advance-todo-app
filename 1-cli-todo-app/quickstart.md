# Quickstart Guide: CLI Todo Application

## Prerequisites

- Python 3.13 or higher
- Basic command line knowledge

## Setup

1. Clone or download the repository
2. Navigate to the project directory in your terminal

## Running the Application

To run the CLI Todo Application, execute the following command from the project root:

```bash
python -m src.app
```

## Using the Application

Once the application starts, you'll see the main menu:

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

1. Select option `1` from the menu
2. Enter the task title (required)
3. Enter the task description (optional)
4. Select the priority level (1: Low, 2: Medium, 3: High)

### Viewing Tasks

1. Select option `2` from the menu
2. Choose to view: All tasks, Completed tasks only, or Pending tasks only
3. Tasks will be displayed in a tabular format

### Updating a Task

1. Select option `3` from the menu
2. Enter the task ID you want to update
3. Enter new values for title, description, or priority (or press Enter to keep current values)

### Deleting a Task

1. Select option `4` from the menu
2. Enter the task ID you want to delete
3. Confirm the deletion

### Marking Task Complete/Incomplete

1. Select option `5` from the menu
2. Enter the task ID you want to update
3. The task status will toggle between Complete and Incomplete

### Searching Tasks

1. Select option `6` from the menu
2. Enter a search term to find tasks by title
3. Matching tasks will be displayed

### Sorting Tasks

1. Select option `7` from the menu
2. Choose the sorting criteria: Priority, Creation Time, or Title
3. Choose the order: Ascending or Descending

### Clearing Completed Tasks

1. Select option `8` from the menu
2. All completed tasks will be removed from the list
3. The number of cleared tasks will be displayed

### Viewing Statistics

1. Select option `9` from the menu
2. View the total number of tasks, completed tasks, and pending tasks

### Exiting the Application

1. Select option `0` from the menu
2. The application will close

## Error Handling

The application handles errors gracefully:

- Invalid task IDs will show appropriate error messages
- Empty titles will be rejected when adding tasks
- Invalid menu choices will prompt for a valid selection
- The application will never crash due to user input

## Troubleshooting

- If you get an import error, ensure you're running from the project root directory
- If the application doesn't start, verify you have Python 3.13+ installed
- If you encounter any issues, all operations provide clear error messages to help diagnose the problem