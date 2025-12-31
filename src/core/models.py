from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from enum import Enum


class TaskStatus(Enum):
    PENDING = "Pending"
    COMPLETED = "Completed"


class TaskPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class Task:
    """
    Represents a task in the todo application.
    
    Attributes:
        id: Unique identifier for the task
        title: Title of the task (required)
        description: Description of the task (optional)
        status: Current status of the task (Pending/Completed)
        created_at: Timestamp when the task was created
        updated_at: Timestamp when the task was last updated
        priority: Priority level of the task (low/medium/high)
    """
    id: int
    title: str
    description: Optional[str] = None
    status: TaskStatus = TaskStatus.PENDING
    created_at: datetime = None
    updated_at: datetime = None
    priority: TaskPriority = TaskPriority.MEDIUM

    def __post_init__(self):
        """Initialize timestamps if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()

    def mark_complete(self):
        """Mark the task as completed and update the timestamp."""
        self.status = TaskStatus.COMPLETED
        self.updated_at = datetime.now()

    def mark_incomplete(self):
        """Mark the task as incomplete and update the timestamp."""
        self.status = TaskStatus.PENDING
        self.updated_at = datetime.now()

    def update_task(self, title: str = None, description: str = None, priority: TaskPriority = None):
        """Update task details and update the timestamp."""
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        if priority is not None:
            self.priority = priority
        self.updated_at = datetime.now()

    def __str__(self):
        """String representation of the task."""
        return f"Task(id={self.id}, title='{self.title}', status={self.status.value}, priority={self.priority.value})"