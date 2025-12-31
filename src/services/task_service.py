from typing import List, Optional
from ..core.models import Task, TaskStatus, TaskPriority
from ..core.storage import InMemoryStorage


class TaskService:
    """
    Business logic layer for task management.
    Handles all operations related to tasks.
    """
    
    def __init__(self, storage: InMemoryStorage):
        self.storage = storage
    
    def add_task(self, title: str, description: Optional[str] = None, 
                 priority: TaskPriority = TaskPriority.MEDIUM) -> Task:
        """
        Add a new task with the provided details.
        
        Args:
            title: Title of the task (required)
            description: Description of the task (optional)
            priority: Priority level of the task (default: medium)
        
        Returns:
            The created Task object
        """
        if not title or not title.strip():
            raise ValueError("Title is required and cannot be empty")
        
        # Create a new task with auto-incremented ID
        task = Task(
            id=0,  # Will be assigned by storage
            title=title.strip(),
            description=description.strip() if description else None,
            priority=priority
        )
        
        return self.storage.add_task(task)
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID."""
        return self.storage.get_task(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """Get all tasks."""
        return self.storage.get_all_tasks()
    
    def get_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """Get tasks filtered by status."""
        return self.storage.get_tasks_by_status(status)
    
    def update_task(self, task_id: int, title: Optional[str] = None, 
                    description: Optional[str] = None, 
                    priority: Optional[TaskPriority] = None) -> Optional[Task]:
        """
        Update an existing task with the provided details.
        
        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)
            priority: New priority (optional)
        
        Returns:
            The updated Task object or None if task doesn't exist
        """
        task = self.storage.get_task(task_id)
        if not task:
            return None
        
        # Update task details if provided
        if title is not None:
            task.title = title.strip()
        if description is not None:
            task.description = description.strip()
        if priority is not None:
            task.priority = priority
        
        task.updated_at = task.updated_at  # This will update the timestamp via the model's logic
        return self.storage.update_task(task_id, task)
    
    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID."""
        return self.storage.delete_task(task_id)
    
    def mark_task_complete(self, task_id: int) -> Optional[Task]:
        """Mark a task as complete."""
        task = self.storage.get_task(task_id)
        if task:
            task.mark_complete()
            return self.storage.update_task(task_id, task)
        return None
    
    def mark_task_incomplete(self, task_id: int) -> Optional[Task]:
        """Mark a task as incomplete."""
        task = self.storage.get_task(task_id)
        if task:
            task.mark_incomplete()
            return self.storage.update_task(task_id, task)
        return None
    
    def clear_completed_tasks(self) -> int:
        """Remove all completed tasks."""
        return self.storage.clear_completed_tasks()
    
    def search_tasks_by_title(self, title: str) -> List[Task]:
        """Search tasks by title (case-insensitive partial match)."""
        if not title:
            return []
        return self.storage.search_tasks_by_title(title)
    
    def sort_tasks(self, sort_by: str, reverse: bool = False) -> List[Task]:
        """
        Sort tasks by specified attribute.
        sort_by options: 'priority', 'created_at', 'updated_at', 'title'
        """
        return self.storage.sort_tasks(sort_by, reverse)
    
    def get_task_count(self) -> int:
        """Get the total number of tasks."""
        return self.storage.get_task_count()
    
    def get_completed_task_count(self) -> int:
        """Get the number of completed tasks."""
        return self.storage.get_completed_task_count()
    
    def get_pending_task_count(self) -> int:
        """Get the number of pending tasks."""
        return self.storage.get_pending_task_count()
    
    def get_statistics(self) -> dict:
        """Get statistics about tasks."""
        return {
            "total": self.get_task_count(),
            "completed": self.get_completed_task_count(),
            "pending": self.get_pending_task_count()
        }