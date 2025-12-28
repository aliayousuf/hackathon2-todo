# Contract: TaskManager Interface

## Overview
The TaskManager class provides the core business logic for the console todo application. It handles all CRUD operations for tasks and manages the in-memory storage.

## Public Methods

### 1. `add_task(self, title: str, description: str = "") -> int`
- **Purpose**: Add a new task to the collection
- **Input**:
  - title (str): Task title, 1-200 characters
  - description (str): Optional task description, max 1000 characters
- **Output**: int - The ID of the newly created task
- **Errors**: ValueError if title validation fails
- **Side effects**: Modifies internal task storage

### 2. `get_all_tasks(self) -> List[Task]`
- **Purpose**: Retrieve all tasks in the collection
- **Input**: None
- **Output**: List[Task] - All tasks in storage order
- **Errors**: None
- **Side effects**: None

### 3. `get_task_by_id(self, task_id: int) -> Task`
- **Purpose**: Retrieve a specific task by its ID
- **Input**: task_id (int): The ID of the task to retrieve
- **Output**: Task - The requested task object
- **Errors**: KeyError if task ID doesn't exist
- **Side effects**: None

### 4. `update_task(self, task_id: int, title: str = None, description: str = None) -> None`
- **Purpose**: Update an existing task's title or description
- **Input**:
  - task_id (int): ID of task to update
  - title (str, optional): New title (if provided)
  - description (str, optional): New description (if provided)
- **Output**: None
- **Errors**: KeyError if task ID doesn't exist, ValueError if validation fails
- **Side effects**: Modifies existing task

### 5. `delete_task(self, task_id: int) -> None`
- **Purpose**: Remove a task from the collection
- **Input**: task_id (int): ID of task to delete
- **Output**: None
- **Errors**: KeyError if task ID doesn't exist
- **Side effects**: Removes task from storage

### 6. `mark_task_complete(self, task_id: int) -> None`
- **Purpose**: Mark a task as completed
- **Input**: task_id (int): ID of task to mark complete
- **Output**: None
- **Errors**: KeyError if task ID doesn't exist
- **Side effects**: Updates task completion status to True

### 7. `mark_task_incomplete(self, task_id: int) -> None`
- **Purpose**: Mark a task as incomplete
- **Input**: task_id (int): ID of task to mark incomplete
- **Output**: None
- **Errors**: KeyError if task ID doesn't exist
- **Side effects**: Updates task completion status to False

### 8. `get_next_id(self) -> int`
- **Purpose**: Get the next available task ID
- **Input**: None
- **Output**: int - Next available ID
- **Errors**: None
- **Side effects**: None

## Error Contract
- **ValueError**: Thrown for invalid input (title/description validation failures)
- **KeyError**: Thrown when a task ID doesn't exist

## Usage Example
```python
from todo.manager import TaskManager

manager = TaskManager()
task_id = manager.add_task("Buy groceries", "Get milk and bread")
all_tasks = manager.get_all_tasks()
manager.mark_task_complete(task_id)
manager.delete_task(task_id)
```

## Future Evolution Notes
- Storage mechanism could be swapped out (to file, database) without changing the interface
- Additional methods could be added for searching, filtering, or bulk operations
- Thread safety could be added if needed for multi-user scenarios