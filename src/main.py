"""
Main entry point for the console todo application.

This module implements the main application loop that initializes
the task manager and runs the CLI interface.
"""

from .managers.task_manager import TaskManager
from .cli.cli import main_menu


def main():
    """
    Implement main application loop.
    """
    print("Welcome to the Todo Application!")
    
    # Initialize the task manager
    task_manager = TaskManager()
    
    # Run the main menu loop
    while True:
        should_continue = main_menu(task_manager)
        if not should_continue:
            break


if __name__ == "__main__":
    main()