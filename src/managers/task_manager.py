"""
TaskManager class for the console todo application.

This module implements the TaskManager class that manages the collection
of tasks in memory with methods for CRUD operations.
"""

from typing import List, Optional
from ..models.task import Task


class TaskManager:
    """
    Manages the collection of tasks in memory.

    Responsibilities:
    - Store tasks in an in-memory collection
    - Generate unique incremental IDs for new tasks
    - Provide methods for CRUD operations on tasks
    - Maintain the integrity of the task collection
    """

    def __init__(self):
        """Initialize the TaskManager with an empty list of tasks and next ID tracker."""
        self.tasks: List[Task] = []
        self._next_id: int = 1

    def _generate_id(self) -> int:
        """
        Generate a unique incremental ID for a new task.

        Returns:
            int: The next available unique ID
        """
        new_id = self._next_id
        self._next_id += 1
        return new_id

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Creates and adds a new task.

        Args:
            title (str): The title of the task
            description (str, optional): The description of the task. Defaults to "".

        Returns:
            Task: The newly created task object
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        task_id = self._generate_id()
        task = Task(id=task_id, title=title.strip(), description=description.strip())
        self.tasks.append(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Returns all tasks.

        Returns:
            List[Task]: A list of all tasks in the manager
        """
        return self.tasks.copy()

    def toggle_task_completion(self, task_id: int) -> Task:
        """
        Toggles the completion status of a task.

        Args:
            task_id (int): The ID of the task to toggle

        Returns:
            Task: The updated task object

        Raises:
            ValueError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        task.completed = not task.completed
        return task

    def get_task_by_id(self, task_id: int) -> Task:
        """
        Returns a specific task by ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task with the specified ID

        Raises:
            ValueError: If no task with the given ID exists
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} does not exist")

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Task:
        """
        Updates a task.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): The new title for the task
            description (str, optional): The new description for the task

        Returns:
            Task: The updated task object

        Raises:
            ValueError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)

        if title is not None:
            title = title.strip()
            if not title:
                raise ValueError("Task title cannot be empty")
            task.title = title

        if description is not None:
            task.description = description.strip()

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task by ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if it didn't exist

        Raises:
            ValueError: If no task with the given ID exists
        """
        task = self.get_task_by_id(task_id)
        self.tasks.remove(task)
        return True