# Quickstart: Console Todo Application

## Setup

1. Ensure Python 3.13+ is installed
2. Install UV package manager: `pip install uv`
3. Navigate to the project directory: `cd phase-1-console/`
4. Install dependencies: `uv sync` or `uv pip install -e .`

## Usage

### Running the Application
```bash
cd phase-1-console/
python -m todo.main
```

### Menu Options
1. **View Tasks**: Display all tasks with ID, title, completion status, and timestamp
2. **Add Task**: Create a new task with title and optional description
3. **Update Task**: Modify existing task title or description
4. **Delete Task**: Remove a task (with confirmation)
5. **Mark Complete/Incomplete**: Toggle task completion status
6. **Exit**: Quit the application with non-persistence warning

### Example Workflow
```
Welcome to Todo App!
1. View Tasks
2. Add Task
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit
Select an option: 2
Enter task title: Buy groceries
Enter task description (optional): Get milk, bread, eggs
Task added successfully!

1. View Tasks
2. Add Task
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit
Select an option: 1
ID: 1 | Title: Buy groceries | Status: ❏ | Created: 2025-12-28 10:30:00
```

## TDD Workflow

1. Write a test in the appropriate test file (test_models.py, test_manager.py, or test_ui.py)
2. Run tests: `pytest` (should fail - Red phase)
3. Implement minimal code to pass the test
4. Run tests again: `pytest` (should pass - Green phase)
5. Refactor code if needed while keeping tests passing