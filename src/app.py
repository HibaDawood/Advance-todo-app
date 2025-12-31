#!/usr/bin/env python3
"""
Main entry point for the TODO CLI Application.

This application provides a command-line interface for managing tasks with full CRUD functionality
and additional features like search, sort, statistics, and more.
"""

from .core.storage import InMemoryStorage
from .services.task_service import TaskService
from .cli.menu import CLIMenu


def main():
    """
    Initialize and run the TODO CLI Application.
    Sets up the storage, service, and CLI menu, then starts the application loop.
    """
    # Initialize the storage
    storage = InMemoryStorage()
    
    # Initialize the task service with the storage
    task_service = TaskService(storage)
    
    # Initialize the CLI menu with the task service
    cli_menu = CLIMenu(task_service)
    
    # Run the application
    cli_menu.run()


if __name__ == "__main__":
    main()