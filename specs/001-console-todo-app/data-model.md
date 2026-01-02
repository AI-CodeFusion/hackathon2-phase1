# Data Model for Console Todo Application

## Task Entity

**Description**: Represents a single todo item in the application

**Fields**:
- `id` (int): Unique incremental identifier for the task
- `title` (str): Required title of the task
- `description` (str, optional): Optional detailed description of the task
- `completed` (bool): Boolean indicating whether the task is completed

**Validation Rules**:
- `id` must be a unique positive integer
- `title` must be a non-empty string
- `completed` must be a boolean value (default: False)

**State Transitions**:
- New task: `completed = False`
- Mark complete: `completed` changes from `False` to `True`
- Mark incomplete: `completed` changes from `True` to `False`

## TaskManager Entity

**Description**: Manages the collection of tasks in memory

**Responsibilities**:
- Store tasks in an in-memory collection
- Generate unique incremental IDs for new tasks
- Provide methods for CRUD operations on tasks
- Maintain the integrity of the task collection

**Methods**:
- `add_task(title: str, description: str = None) -> Task`: Creates and adds a new task
- `get_all_tasks() -> List[Task]`: Returns all tasks
- `get_task_by_id(task_id: int) -> Task`: Returns a specific task by ID
- `update_task(task_id: int, title: str = None, description: str = None) -> Task`: Updates a task
- `delete_task(task_id: int) -> bool`: Deletes a task by ID
- `toggle_task_completion(task_id: int) -> Task`: Toggles the completion status of a task