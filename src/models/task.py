"""
Task dataclass definition for the console todo application.

This module defines the Task dataclass that represents a single todo item
with id, title, description, and completion status.
"""

from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo item in the application.
    
    Attributes:
        id (int): Unique incremental identifier for the task
        title (str): Required title of the task
        description (str, optional): Optional detailed description of the task
        completed (bool): Boolean indicating whether the task is completed
    """
    
    id: int
    title: str
    description: str = ""
    completed: bool = False