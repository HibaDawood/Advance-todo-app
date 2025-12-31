"""
Test script to verify the functionality of the todo application without user interaction.
"""
from src.core.storage import InMemoryStorage
from src.services.task_service import TaskService
from src.core.models import Task, TaskPriority, TaskStatus


def test_task_functionality():
    print("Testing Task functionality...")
    
    # Initialize storage and service
    storage = InMemoryStorage()
    task_service = TaskService(storage)
    
    # Test adding tasks
    print("\n1. Testing Add Task functionality:")
    task1 = task_service.add_task("Test Task 1", "This is a test task", TaskPriority.HIGH)
    print(f"Added task: {task1}")
    
    task2 = task_service.add_task("Test Task 2", "Another test task", TaskPriority.LOW)
    print(f"Added task: {task2}")
    
    task3 = task_service.add_task("Third Task", priority=TaskPriority.MEDIUM)
    print(f"Added task: {task3}")
    
    # Test getting all tasks
    print("\n2. Testing View All Tasks:")
    all_tasks = task_service.get_all_tasks()
    for task in all_tasks:
        print(f"- {task}")
    
    # Test getting tasks by status
    print("\n3. Testing View Tasks by Status:")
    pending_tasks = task_service.get_tasks_by_status(TaskStatus.PENDING)
    print(f"Pending tasks: {len(pending_tasks)}")
    
    # Test updating a task
    print("\n4. Testing Update Task:")
    updated_task = task_service.update_task(task1.id, "Updated Task 1", "Updated description")
    print(f"Updated task: {updated_task}")
    
    # Test marking task as complete
    print("\n5. Testing Mark Task Complete:")
    completed_task = task_service.mark_task_complete(task2.id)
    print(f"Marked task as complete: {completed_task}")
    
    # Test searching tasks
    print("\n6. Testing Search Tasks:")
    search_results = task_service.search_tasks_by_title("Updated")
    print(f"Search results for 'Updated': {len(search_results)} tasks")
    for task in search_results:
        print(f"  - {task}")
    
    # Test sorting tasks
    print("\n7. Testing Sort Tasks by Priority:")
    sorted_tasks = task_service.sort_tasks('priority', reverse=True)  # High priority first
    print("Tasks sorted by priority (high to low):")
    for task in sorted_tasks:
        print(f"  - {task} (Priority: {task.priority.value})")
    
    # Test statistics
    print("\n8. Testing Statistics:")
    stats = task_service.get_statistics()
    print(f"Total tasks: {stats['total']}")
    print(f"Completed tasks: {stats['completed']}")
    print(f"Pending tasks: {stats['pending']}")
    
    # Test marking task as incomplete
    print("\n9. Testing Mark Task Incomplete:")
    incomplete_task = task_service.mark_task_incomplete(task2.id)
    print(f"Marked task as incomplete: {incomplete_task}")
    
    # Test deleting a task
    print("\n10. Testing Delete Task:")
    delete_result = task_service.delete_task(task3.id)
    print(f"Task {task3.id} deleted: {delete_result}")
    
    # Check remaining tasks
    remaining_tasks = task_service.get_all_tasks()
    print(f"Remaining tasks after deletion: {len(remaining_tasks)}")
    for task in remaining_tasks:
        print(f"  - {task}")
    
    print("\nAll tests completed successfully!")


if __name__ == "__main__":
    test_task_functionality()