"""
CLI interface for the console todo application using Rich.

This module implements the command-line interface with Rich for
enhanced display and user interaction.
"""

from typing import Optional
from rich.console import Console
from rich.prompt import Prompt
from rich.table import Table
from rich import print
from ..managers.task_manager import TaskManager


console = Console()


def add_task_cli(task_manager: TaskManager) -> None:
    """
    Create CLI function for adding tasks.
    
    Args:
        task_manager (TaskManager): The task manager instance to add tasks to
    """
    try:
        # Implement input validation for task title
        while True:
            title = Prompt.ask("[bold blue]Enter task title[/bold blue]").strip()
            if title:
                break
            print("[red]Task title cannot be empty. Please enter a valid title.[/red]")
        
        # Add user prompts for task title and optional description
        # Ask if user wants to add a description
        add_description = Prompt.ask(
            "[bold blue]Add description? (y/n)[/bold blue]", 
            choices=["y", "n"], 
            default="n"
        )
        
        description = ""
        if add_description.lower() == "y":
            description = Prompt.ask("[bold blue]Enter task description (optional)[/bold blue]")
        
        task = task_manager.add_task(title, description)
        print(f"[green]✓ Task added successfully![/green] (ID: {task.id})")
        
    except ValueError as e:
        print(f"[red]Error: {e}[/red]")
    except KeyboardInterrupt:
        print("\n[yellow]Operation cancelled.[/yellow]")


def view_tasks_cli(task_manager: TaskManager) -> None:
    """
    Create CLI function for viewing tasks.
    
    Args:
        task_manager (TaskManager): The task manager instance to get tasks from
    """
    try:
        tasks = task_manager.get_all_tasks()

        if not tasks:
            print("[yellow]No tasks found.[/yellow]")
            return

        # Implement Rich table display for tasks with status indicators
        table = Table(title="Task List")
        table.add_column("ID", style="cyan", no_wrap=True)
        table.add_column("Status", style="magenta")
        table.add_column("Title", style="green")
        table.add_column("Description", style="blue")

        # Format task display with ID, title, description, and completion status
        # Use [x] for completed tasks and [ ] for incomplete tasks
        for task in tasks:
            status = "[green][x][/green]" if task.completed else "[red][ ][/red]"
            table.add_row(
                str(task.id),
                status,
                task.title,
                task.description
            )

        console.print(table)

    except Exception as e:
        print(f"[red]Error displaying tasks: {e}[/red]")


def toggle_task_completion_cli(task_manager: TaskManager) -> None:
    """
    Create CLI function for toggling task completion.
    
    Args:
        task_manager (TaskManager): The task manager instance to toggle task completion
    """
    try:
        if not task_manager.get_all_tasks():
            print("[yellow]No tasks available. Add some tasks first.[/yellow]")
            return

        # Implement user prompts for task ID selection
        task_id = Prompt.ask("[bold blue]Enter task ID to toggle completion status[/bold blue]")

        try:
            task_id = int(task_id)
        except ValueError:
            print("[red]Invalid task ID. Please enter a number.[/red]")
            return

        # Connect CLI toggle function to TaskManager.toggle_task_completion method
        task = task_manager.toggle_task_completion(task_id)

        status = "completed" if task.completed else "incomplete"
        print(f"[green]✓ Task '{task.title}' marked as {status}![/green]")

    except ValueError as e:
        # Add error handling for invalid task IDs
        print(f"[red]Error: {e}[/red]")
    except KeyboardInterrupt:
        print("\n[yellow]Operation cancelled.[/yellow]")


def update_task_cli(task_manager: TaskManager) -> None:
    """
    Create CLI function for updating tasks.
    
    Args:
        task_manager (TaskManager): The task manager instance to update tasks
    """
    try:
        if not task_manager.get_all_tasks():
            print("[yellow]No tasks available. Add some tasks first.[/yellow]")
            return

        # Implement user prompts for task ID and new title/description
        task_id = Prompt.ask("[bold blue]Enter task ID to update[/bold blue]")

        try:
            task_id = int(task_id)
        except ValueError:
            print("[red]Invalid task ID. Please enter a number.[/red]")
            return

        # Get the current task to show existing values
        current_task = task_manager.get_task_by_id(task_id)
        print(f"[blue]Current task: {current_task.title}[/blue]")

        # Ask for new title
        new_title = Prompt.ask(
            "[bold blue]Enter new title (leave blank to keep current)[/bold blue]",
            default=current_task.title
        )

        # Ask for new description
        new_description = Prompt.ask(
            "[bold blue]Enter new description (leave blank to keep current)[/bold blue]",
            default=current_task.description
        )

        # Connect CLI update function to TaskManager.update_task method
        updated_task = task_manager.update_task(
            task_id,
            title=new_title if new_title != current_task.title else None,
            description=new_description if new_description != current_task.description else None
        )

        # Add success feedback message after update
        print(f"[green]✓ Task updated successfully![/green]")

    except ValueError as e:
        # Add error handling for invalid task IDs
        print(f"[red]Error: {e}[/red]")
    except KeyboardInterrupt:
        print("\n[yellow]Operation cancelled.[/yellow]")


def delete_task_cli(task_manager: TaskManager) -> None:
    """
    Create CLI function for deleting tasks.

    Args:
        task_manager (TaskManager): The task manager instance to delete tasks from
    """
    try:
        if not task_manager.get_all_tasks():
            print("[yellow]No tasks available to delete.[/yellow]")
            return

        # Implement user prompts for task ID selection
        task_id = Prompt.ask("[bold blue]Enter task ID to delete[/bold blue]")

        try:
            task_id = int(task_id)
        except ValueError:
            print("[red]Invalid task ID. Please enter a number.[/red]")
            return

        # Add confirmation prompt before deletion
        task = task_manager.get_task_by_id(task_id)
        confirm = Prompt.ask(
            f"[bold red]Are you sure you want to delete task '{task.title}'? (y/n)[/bold red]",
            choices=["y", "n"],
            default="n"
        )

        if confirm.lower() != "y":
            print("[yellow]Deletion cancelled.[/yellow]")
            return

        # Connect CLI delete function to TaskManager.delete_task method
        success = task_manager.delete_task(task_id)

        if success:
            # Add success feedback message after deletion
            print(f"[green]✓ Task '{task.title}' deleted successfully![/green]")
        else:
            print("[red]Failed to delete task.[/red]")

    except ValueError as e:
        # Add error handling for invalid task IDs
        print(f"[red]Error: {e}[/red]")
    except KeyboardInterrupt:
        print("\n[yellow]Operation cancelled.[/yellow]")


def main_menu(task_manager: TaskManager) -> bool:
    """
    Create main menu interface with all task operations.

    Args:
        task_manager (TaskManager): The task manager instance to use for operations

    Returns:
        bool: True to continue running, False to exit
    """
    print("\n[bold cyan]=== Todo Application ===[/bold cyan]")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Complete/Incomplete")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Exit")

    try:
        choice = Prompt.ask("\n[bold blue]Select an option (1-6)[/bold blue]", choices=["1", "2", "3", "4", "5", "6"])

        if choice == "1":
            add_task_cli(task_manager)
        elif choice == "2":
            view_tasks_cli(task_manager)
        elif choice == "3":
            toggle_task_completion_cli(task_manager)
        elif choice == "4":
            update_task_cli(task_manager)
        elif choice == "5":
            delete_task_cli(task_manager)
        elif choice == "6":
            # Add graceful exit option to the main menu
            print("[yellow]Goodbye![/yellow]")
            return False  # Exit the application

        # Add clear prompts and feedback for all user interactions
        if choice in ["1", "2", "3", "4", "5"]:
            input("\nPress Enter to continue...")

        return True  # Continue running

    except KeyboardInterrupt:
        print("\n[yellow]Goodbye![/yellow]")
        return False