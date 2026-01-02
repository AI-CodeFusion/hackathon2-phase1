# Console Todo Application

A simple in-memory Python console Todo application that allows users to manage tasks through a command-line interface.

## Features

- Add new tasks with title and optional description
- View all tasks with clear status indicators
- Mark tasks as complete/incomplete
- Update task details
- Delete tasks by ID
- Interactive menu-driven interface

## Requirements

- Python 3.13+
- uv package manager
- Rich library

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Create a virtual environment: `uv venv`
4. Activate the virtual environment: `source .venv/bin/activate` (Linux/Mac) or `source .venv/Scripts/activate` (Windows)
5. Install dependencies: `uv pip install rich`

## Usage

Run the application:

```bash
python -m src.main
```

The interactive CLI menu will start, allowing you to perform task operations:
- Add Task: Create new tasks with title and optional description
- View Tasks: Display all tasks with status indicators
- Mark Task Complete/Incomplete: Toggle task completion status
- Update Task: Modify existing task details
- Delete Task: Remove tasks by ID
- Exit: Close the application

## Architecture

The application follows a clean, modular architecture with separation of concerns:

- `src/models/task.py`: Defines the Task dataclass
- `src/managers/task_manager.py`: Implements task management logic
- `src/cli/cli.py`: Contains CLI interface functions
- `src/main.py`: Main application entry point

## License

This project is licensed under the terms specified in the project constitution.