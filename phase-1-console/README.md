# Phase I Console Todo Application

A simple in-memory console todo application with an interactive menu interface.

## Setup

1. Ensure Python 3.13+ is installed
2. Install dependencies: `pip install -e .` or `uv pip install -e .`
3. Run the application: `python -m todo.main` or `todo`

## Usage

The application provides 6 core operations through a numbered menu:

1. View Tasks - Display all tasks with ID, title, completion status, and timestamp
2. Add Task - Create a new task with title and optional description
3. Update Task - Modify existing task title or description
4. Delete Task - Remove a task (with confirmation)
5. Mark Complete/Incomplete - Toggle task completion status
6. Exit - Quit the application with non-persistence warning

## Development

This project follows a TDD approach. To run tests:

```bash
pytest
```

To run the application in development mode:

```bash
python -m todo.main
```