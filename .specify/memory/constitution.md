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
- Separate modules for: task model, storage manager, and CLI command handlers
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