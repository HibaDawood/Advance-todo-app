# QWEN Todo Application

## Project Overview
This is a CLI-based todo application built with Python 3.13+ following clean architecture principles and spec-driven development.

## Development Notes
- The application uses in-memory storage for Phase 1
- All components are modular and follow separation of concerns
- The code follows PEP-8 standards and clean code practices
- Full CRUD functionality is implemented with additional features

## Architecture Layers
1. **Models Layer** (`/src/core/models.py`): Defines the Task data structure
2. **Storage Layer** (`/src/core/storage.py`): Handles data persistence in memory
3. **Services Layer** (`/src/services/task_service.py`): Implements business logic
4. **CLI Layer** (`/src/cli/menu.py`): Manages user interface and interactions
5. **Application Layer** (`/src/app.py`): Orchestrates all components

## Key Features Implemented
- Add, view, update, and delete tasks
- Mark tasks as complete/incomplete
- Search tasks by title
- Sort tasks by priority, creation time, or title
- Clear completed tasks
- View task statistics

## Testing the Application
To run the application:
```bash
python -m src.app
```

## Future Enhancements (Phase 2+)
- Add database storage (SQLite, PostgreSQL)
- Add user authentication
- Add task categories/tags
- Add due dates and reminders
- Add export functionality
- Create a web interface

## Files Created
- `/src/app.py` - Main application entry point
- `/src/core/models.py` - Task model definition
- `/src/core/storage.py` - In-memory storage implementation
- `/src/services/task_service.py` - Business logic layer
- `/src/cli/menu.py` - CLI interface
- `/specs-history/*.spec` - Feature specifications
- `README.md` - Project documentation
- `QWEN.md` - Development notes