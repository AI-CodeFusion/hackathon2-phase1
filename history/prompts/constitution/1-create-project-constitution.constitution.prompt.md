---
id: 1
title: create-project-constitution
stage: constitution
date_iso: 2026-01-02
surface: agent
model: Qwen
feature: none
branch: main
user: user
command: /sp.constitution
labels: ["governance", "standards", "project-setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
prompt_text: |
  /sp.constitution Your task is to generate the content for the constitution file constitution.md.

  The constitution must define the immutable principles, constraints, coding standards, and guidelines that will govern all future specifications, planning, tasks, and implementation in this project.

  Key principles to include:

  - Technology constraints:
    - Use Python 3.13+
    - In-memory storage only (no database or file persistence)
    - No external dependencies beyond the Python standard library
    - Managed with uv for virtual environment and scripting

  - Project structure:
    - Clean, modular Python project layout
    - /src folder containing the main package/code
    - Main entry point: src/main.py with a simple CLI loop
    - Separate modules for task model, storage, and CLI commands

  - Code quality and style:
    - Follow PEP 8 style guidelines
    - Use type hints everywhere
    - Write clear, readable, well-documented code with docstrings
    - Prefer simple, explicit code over clever shortcuts
    - Defensive programming: validate inputs and handle errors gracefully

  - Architectural principles:
    - Separation of concerns (model, storage, UI/CLI)
    - Tasks stored in a simple in-memory list or manager class
    - Unique incremental integer IDs for tasks
    - Task model: id (int), title (str), description (str, optional), completed (bool)

  - Development process rules:
    - No code is written until specifications, plan, and tasks are complete and validated
    - All implementation must trace back to explicit tasks
    - Prioritize simplicity, reliability, and user-friendly console experience

  - Console application behavior:
    - Interactive command-line menu or command-based interface
    - Clear prompts and feedback
    - Status indicators when listing tasks (e.g., [x] for completed)
    - Graceful handling of invalid inputs

  Output only the full Markdown content for the constitution file, starting with a top-level heading "# Project Constitution" followed by sections for Principles, Constraints, Standards, etc. Make it comprehensive, strict, and actionable so that any AI agent will strictly adhere to these rules throughout the project.
response_text: |
  Created a comprehensive project constitution file at .specify/memory/constitution.md that defines all the required principles, constraints, coding standards, and guidelines. The constitution includes sections on technology constraints, project structure, code quality, architectural principles, development process rules, and console application behavior. It also includes governance rules and version information.
outcome: |
  Successfully created the project constitution file with all required principles and guidelines.
evaluation: |
  The constitution file has been created with all specified requirements and follows the proper format with appropriate sections and governance information.
---

# User Input and Assistant Response

## User Input
```
/sp.constitution Your task is to generate the content for the constitution file constitution.md.

The constitution must define the immutable principles, constraints, coding standards, and guidelines that will govern all future specifications, planning, tasks, and implementation in this project.

Key principles to include:

- Technology constraints:
  - Use Python 3.13+
  - In-memory storage only (no database or file persistence)
  - No external dependencies beyond the Python standard library
  - Managed with uv for virtual environment and scripting

- Project structure:
  - Clean, modular Python project layout
  - /src folder containing the main package/code
  - Main entry point: src/main.py with a simple CLI loop
  - Separate modules for task model, storage, and CLI commands

- Code quality and style:
  - Follow PEP 8 style guidelines
  - Use type hints everywhere
  - Write clear, readable, well-documented code with docstrings
  - Prefer simple, explicit code over clever shortcuts
  - Defensive programming: validate inputs and handle errors gracefully

- Architectural principles:
  - Separation of concerns (model, storage, UI/CLI)
  - Tasks stored in a simple in-memory list or manager class
  - Unique incremental integer IDs for tasks
  - Task model: id (int), title (str), description (str, optional), completed (bool)

- Development process rules:
  - No code is written until specifications, plan, and tasks are complete and validated
  - All implementation must trace back to explicit tasks
  - Prioritize simplicity, reliability, and user-friendly console experience

- Console application behavior:
  - Interactive command-line menu or command-based interface
  - Clear prompts and feedback
  - Status indicators when listing tasks (e.g., [x] for completed)
  - Graceful handling of invalid inputs

Output only the full Markdown content for the constitution file, starting with a top-level heading "# Project Constitution" followed by sections for Principles, Constraints, Standards, etc. Make it comprehensive, strict, and actionable so that any AI agent will strictly adhere to these rules throughout the project.
```

## Assistant Response
```
<!-- SYNC IMPACT REPORT
Version change: N/A (new file) → 1.0.0
Modified principles: N/A
Added sections: All sections are new
Removed sections: N/A
Templates requiring updates: 
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated  
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ✅ reviewed
- README.md ⚠ pending
Follow-up TODOs: None
-->

# TaskFlow Constitution

## Core Principles

### I. Technology Constraints
All development must adhere to strict technology constraints: Use Python 3.13+ exclusively; Implement in-memory storage only with no database or file persistence; Depend only on the Python standard library with no external packages; Manage the project with uv for virtual environments and scripting.

### II. Project Structure
Maintain a clean, modular Python project layout with a /src folder containing the main package/code; Establish src/main.py as the main entry point with a simple CLI loop; Create separate modules for task model, storage, and CLI commands to ensure proper separation of concerns.

### III. Code Quality and Style
Follow PEP 8 style guidelines rigorously; Use type hints everywhere for improved code clarity and maintainability; Write clear, readable, well-documented code with comprehensive docstrings; Prefer simple, explicit code over clever shortcuts that reduce readability; Practice defensive programming by validating inputs and handling errors gracefully.

### IV. Architectural Principles
Implement clear separation of concerns between model, storage, and UI/CLI layers; Store tasks in a simple in-memory list or manager class; Assign unique incremental integer IDs for all tasks; Define a consistent task model with id (int), title (str), description (str, optional), and completed (bool) fields.

### V. Development Process Rules
No code implementation is permitted until specifications, plan, and tasks are complete and validated; All implementation must trace back to explicit tasks defined in the project plan; Prioritize simplicity, reliability, and user-friendly console experience in all development decisions.

### VI. Console Application Behavior
Provide an interactive command-line menu or command-based interface; Ensure clear prompts and feedback for all user interactions; Display status indicators when listing tasks (e.g., [x] for completed, [ ] for pending); Implement graceful handling of invalid inputs with helpful error messages.

## Additional Constraints

### Technology Stack Requirements
- Python 3.13+ is the only supported runtime environment
- In-memory storage only - no file persistence or database dependencies
- Python standard library only - no external packages beyond uv for project management
- uv for virtual environment management and scripting

### Project Structure Standards
- /src directory contains all main application code
- src/main.py serves as the primary application entry point
- Separate modules for: task model, storage, and CLI command handlers
- Clean, modular architecture with clear separation of concerns

## Development Workflow

### Implementation Requirements
- Specifications, plan, and tasks must be complete before any code implementation
- All code changes must be traceable to specific tasks in the project plan
- Code reviews must verify compliance with all constitution principles
- Type hints are mandatory for all function signatures

### Quality Gates
- All code must follow PEP 8 style guidelines
- Comprehensive type hinting required throughout the codebase
- Proper error handling and input validation mandatory
- Clear, comprehensive docstrings for all modules, classes, and functions

## Governance

This constitution supersedes all other development practices and guidelines in this project. All amendments to this constitution require explicit documentation, team approval, and a migration plan for existing code. All pull requests and code reviews must verify compliance with these principles. Complexity must be justified with clear benefits that outweigh the added maintenance burden. This constitution serves as the authoritative guide for all development decisions in the project.

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02
```