from typing import Optional
from datetime import datetime
from ..core.models import Task, TaskStatus, TaskPriority
from ..services.task_service import TaskService


class CLIMenu:
    """
    CLI interface for the todo application.
    Handles user interactions and displays information.
    """
    
    def __init__(self, task_service: TaskService):
        self.task_service = task_service
    
    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("       TODO CLI APPLICATION")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete / Incomplete")
        print("6. Search Tasks")
        print("7. Sort Tasks")
        print("8. Clear Completed Tasks")
        print("9. View Statistics")
        print("0. Exit")
        print("="*40)
    
    def get_user_choice(self) -> str:
        """Get user's menu choice."""
        choice = input("Enter your choice: ").strip()
        return choice
    
    def add_task(self):
        """Add a new task."""
        try:
            title = input("Enter task title: ").strip()
            if not title:
                print("Error: Title cannot be empty!")
                return
            
            description = input("Enter task description (optional): ").strip()
            if not description:
                description = None
                
            print("Select priority: 1. Low, 2. Medium, 3. High")
            priority_choice = input("Enter priority (1-3, default is 2): ").strip()
            
            priority = TaskPriority.MEDIUM  # default
            if priority_choice == '1':
                priority = TaskPriority.LOW
            elif priority_choice == '3':
                priority = TaskPriority.HIGH
            elif priority_choice == '2' or not priority_choice:
                priority = TaskPriority.MEDIUM
            else:
                print("Invalid priority choice. Using default (Medium).")
            
            task = self.task_service.add_task(title, description, priority)
            print(f"Task '{task.title}' added successfully with ID {task.id}!")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An error occurred while adding task: {e}")
    
    def view_tasks(self):
        """View tasks with different filtering options."""
        print("\nView Options:")
        print("1. All Tasks")
        print("2. Completed Tasks Only")
        print("3. Pending Tasks Only")
        
        choice = input("Choose an option (1-3): ").strip()
        
        if choice == '1':
            tasks = self.task_service.get_all_tasks()
            title = "All Tasks"
        elif choice == '2':
            tasks = self.task_service.get_tasks_by_status(TaskStatus.COMPLETED)
            title = "Completed Tasks"
        elif choice == '3':
            tasks = self.task_service.get_tasks_by_status(TaskStatus.PENDING)
            title = "Pending Tasks"
        else:
            print("Invalid choice!")
            return
        
        if not tasks:
            print(f"\nNo {title.lower()} found.")
            return
        
        print(f"\n{title}:")
        print("-" * 100)
        print(f"{'ID':<4} {'Title':<25} {'Status':<12} {'Priority':<10} {'Created At':<20}")
        print("-" * 100)
        
        for task in tasks:
            print(f"{task.id:<4} {task.title[:24]:<25} {task.status.value:<12} "
                  f"{task.priority.value:<10} {task.created_at.strftime('%Y-%m-%d %H:%M'):<20}")
        
        print("-" * 100)
        print(f"Total: {len(tasks)} tasks")
    
    def update_task(self):
        """Update an existing task."""
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found!")
            return
        
        print(f"Current task: {task.title}")
        
        new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
        if not new_title:
            new_title = None
        
        new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()
        if not new_description:
            new_description = None
        
        print(f"Current priority: {task.priority.value}")
        print("Select new priority: 1. Low, 2. Medium, 3. High, or press Enter to keep current")
        priority_choice = input("Enter priority (1-3): ").strip()
        
        new_priority = None
        if priority_choice == '1':
            new_priority = TaskPriority.LOW
        elif priority_choice == '3':
            new_priority = TaskPriority.HIGH
        elif priority_choice == '2':
            new_priority = TaskPriority.MEDIUM
        elif not priority_choice:
            new_priority = None  # Keep current
        else:
            print("Invalid priority choice. Keeping current priority.")
            new_priority = None
        
        try:
            updated_task = self.task_service.update_task(task_id, new_title, new_description, new_priority)
            if updated_task:
                print(f"Task {task_id} updated successfully!")
            else:
                print("Failed to update task.")
        except Exception as e:
            print(f"An error occurred while updating task: {e}")
    
    def delete_task(self):
        """Delete a task by ID."""
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        if self.task_service.delete_task(task_id):
            print(f"Task {task_id} deleted successfully!")
        else:
            print(f"Error: Task with ID {task_id} not found!")
    
    def mark_task_status(self):
        """Toggle task status between complete/incomplete."""
        try:
            task_id = int(input("Enter task ID to mark: "))
        except ValueError:
            print("Error: Invalid task ID. Please enter a number.")
            return
        
        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Error: Task with ID {task_id} not found!")
            return
        
        if task.status == TaskStatus.COMPLETED:
            updated_task = self.task_service.mark_task_incomplete(task_id)
            if updated_task:
                print(f"Task {task_id} marked as incomplete!")
        else:
            updated_task = self.task_service.mark_task_complete(task_id)
            if updated_task:
                print(f"Task {task_id} marked as complete!")
    
    def search_tasks(self):
        """Search tasks by title."""
        title = input("Enter title to search for: ").strip()
        if not title:
            print("Error: Search term cannot be empty!")
            return
        
        tasks = self.task_service.search_tasks_by_title(title)
        
        if not tasks:
            print(f"No tasks found matching '{title}'.")
            return
        
        print(f"\nSearch Results for '{title}':")
        print("-" * 100)
        print(f"{'ID':<4} {'Title':<25} {'Status':<12} {'Priority':<10} {'Created At':<20}")
        print("-" * 100)
        
        for task in tasks:
            print(f"{task.id:<4} {task.title[:24]:<25} {task.status.value:<12} "
                  f"{task.priority.value:<10} {task.created_at.strftime('%Y-%m-%d %H:%M'):<20}")
        
        print("-" * 100)
        print(f"Total: {len(tasks)} tasks")
    
    def sort_tasks(self):
        """Sort tasks by different criteria."""
        print("\nSort Options:")
        print("1. By Priority")
        print("2. By Creation Time")
        print("3. By Title")
        
        choice = input("Choose an option (1-3): ").strip()
        
        if choice == '1':
            sort_by = 'priority'
        elif choice == '2':
            sort_by = 'created_at'
        elif choice == '3':
            sort_by = 'title'
        else:
            print("Invalid choice!")
            return
        
        print("Order: 1. Ascending, 2. Descending")
        order_choice = input("Choose order (1-2, default is 1): ").strip()
        
        reverse = False
        if order_choice == '2':
            reverse = True
        elif order_choice != '1' and order_choice:
            print("Invalid order choice. Using default (Ascending).")
        
        tasks = self.task_service.sort_tasks(sort_by, reverse)
        
        if not tasks:
            print("No tasks to display.")
            return
        
        print(f"\nSorted Tasks ({'Descending' if reverse else 'Ascending'} by {sort_by}):")
        print("-" * 100)
        print(f"{'ID':<4} {'Title':<25} {'Status':<12} {'Priority':<10} {'Created At':<20}")
        print("-" * 100)
        
        for task in tasks:
            print(f"{task.id:<4} {task.title[:24]:<25} {task.status.value:<12} "
                  f"{task.priority.value:<10} {task.created_at.strftime('%Y-%m-%d %H:%M'):<20}")
        
        print("-" * 100)
        print(f"Total: {len(tasks)} tasks")
    
    def clear_completed_tasks(self):
        """Clear all completed tasks."""
        count = self.task_service.clear_completed_tasks()
        print(f"{count} completed task(s) cleared!")
    
    def view_statistics(self):
        """View task statistics."""
        stats = self.task_service.get_statistics()
        
        print("\nTask Statistics:")
        print("-" * 30)
        print(f"Total Tasks: {stats['total']}")
        print(f"Completed:   {stats['completed']}")
        print(f"Pending:     {stats['pending']}")
        print("-" * 30)
    
    def run(self):
        """Run the CLI menu loop."""
        print("Welcome to the TODO CLI Application!")
        
        while True:
            self.display_menu()
            choice = self.get_user_choice()
            
            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_tasks()
            elif choice == '3':
                self.update_task()
            elif choice == '4':
                self.delete_task()
            elif choice == '5':
                self.mark_task_status()
            elif choice == '6':
                self.search_tasks()
            elif choice == '7':
                self.sort_tasks()
            elif choice == '8':
                self.clear_completed_tasks()
            elif choice == '9':
                self.view_statistics()
            elif choice == '0':
                print("Thank you for using the TODO CLI Application. Goodbye!")
                break
            else:
                print("Invalid choice! Please enter a number between 0-9.")
            
            # Pause to let user see the result before showing menu again
            input("\nPress Enter to continue...")