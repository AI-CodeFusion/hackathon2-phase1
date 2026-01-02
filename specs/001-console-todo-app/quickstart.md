# Quickstart Guide for Console Todo Application

## Prerequisites
- Python 3.13+
- uv package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Create a virtual environment: `uv venv`
4. Activate the virtual environment: `source .venv/bin/activate` (Linux/Mac) or `source .venv/Scripts/activate` (Windows)
5. Install dependencies: `uv pip install rich` (if using Rich library) or install any required packages

## Running the Application
1. Navigate to the project root directory
2. Run the application: `python src/main.py`
3. The interactive CLI menu will start, allowing you to perform task operations

## Basic Usage
- Use the menu options to add, view, update, delete, or mark tasks as complete/incomplete
- Tasks are stored in-memory only and will be lost when the application exits
- Each task has a unique ID, title, optional description, and completion status