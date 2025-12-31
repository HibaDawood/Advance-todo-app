from typing import Dict, List, Optional
from .models import Task, TaskStatus
import threading


class InMemoryStorage:
    """
    In-memory storage for tasks.
    Uses a dictionary to store tasks with their IDs as keys.
    Thread-safe implementation using locks.
    """
    
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1
        self._lock = threading.Lock()
        
    def add_task(self, task: Task) -> Task:
        """
        Add a new task to storage.
        Assigns a unique ID to the task if it doesn't have one.
        """
        with self._lock:
            if task.id is None or task.id == 0:
                task.id = self._next_id
                self._next_id += 1
            else:
                # If a specific ID is provided, make sure it's the highest + 1 to maintain sequence
                if task.id >= self._next_id:
                    self._next_id = task.id + 1
            
            self._tasks[task.id] = task
            return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID."""
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """Get all tasks."""
        return list(self._tasks.values())
    
    def get_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """Get tasks filtered by status."""
        return [task for task in self._tasks.values() if task.status == status]
    
    def update_task(self, task_id: int, task: Task) -> Optional[Task]:
        """Update an existing task."""
        with self._lock:
            if task_id in self._tasks:
                self._tasks[task_id] = task
                return task
            return None
    
    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID."""
        with self._lock:
            if task_id in self._tasks:
                del self._tasks[task_id]
                return True
            return False
    
    def clear_completed_tasks(self) -> int:
        """Remove all completed tasks and return the count of deleted tasks."""
        with self._lock:
            completed_tasks = [task_id for task_id, task in self._tasks.items() 
                              if task.status == TaskStatus.COMPLETED]
            for task_id in completed_tasks:
                del self._tasks[task_id]
            return len(completed_tasks)
    
    def search_tasks_by_title(self, title: str) -> List[Task]:
        """Search tasks by title (case-insensitive partial match)."""
        return [task for task in self._tasks.values() 
                if title.lower() in task.title.lower()]
    
    def sort_tasks(self, sort_by: str, reverse: bool = False) -> List[Task]:
        """
        Sort tasks by specified attribute.
        sort_by options: 'priority', 'created_at', 'updated_at', 'title'
        """
        if sort_by == 'priority':
            return sorted(self._tasks.values(), 
                         key=lambda t: (t.priority.value == 'high', t.priority.value == 'medium', t.priority.value == 'low'), 
                         reverse=reverse)
        elif sort_by == 'created_at':
            return sorted(self._tasks.values(), key=lambda t: t.created_at, reverse=reverse)
        elif sort_by == 'updated_at':
            return sorted(self._tasks.values(), key=lambda t: t.updated_at, reverse=reverse)
        elif sort_by == 'title':
            return sorted(self._tasks.values(), key=lambda t: t.title.lower(), reverse=reverse)
        else:
            return list(self._tasks.values())
    
    def get_task_count(self) -> int:
        """Get the total number of tasks."""
        return len(self._tasks)
    
    def get_completed_task_count(self) -> int:
        """Get the number of completed tasks."""
        return len([task for task in self._tasks.values() if task.status == TaskStatus.COMPLETED])
    
    def get_pending_task_count(self) -> int:
        """Get the number of pending tasks."""
        return len([task for task in self._tasks.values() if task.status == TaskStatus.PENDING])