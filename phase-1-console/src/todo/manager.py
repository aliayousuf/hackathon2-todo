"""TaskManager for handling task operations."""

from typing import List, Optional
from .models import Task


class TaskManager:
    """Manages tasks in memory."""

    def __init__(self):
        """Initialize the TaskManager with an empty list of tasks."""
        self._tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> int:
        """Add a new task to the collection.

        Args:
            title: Task title, 1-200 characters
            description: Optional task description, max 1000 characters

        Returns:
            int: The ID of the newly created task

        Raises:
            ValueError: If title validation fails
        """
        # Validate title length
        if len(title) < 1 or len(title) > 200:
            raise ValueError("Task title must be between 1 and 200 characters")

        # Validate description length
        if len(description) > 1000:
            raise ValueError("Task description must be no more than 1000 characters")

        task = Task(
            id=self._next_id,
            title=title,
            description=description if description else None
        )
        self._tasks.append(task)
        task_id = self._next_id
        self._next_id += 1
        return task_id

    def get_all_tasks(self) -> List[Task]:
        """Retrieve all tasks in the collection.

        Returns:
            List[Task]: All tasks in storage order
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Task:
        """Retrieve a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task: The requested task object

        Raises:
            KeyError: If task ID doesn't exist
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        raise KeyError(f"Task with ID {task_id} not found")

    def update_task(self, task_id: int, title: str = None, description: str = None) -> None:
        """Update an existing task's title or description.

        Args:
            task_id: ID of task to update
            title: New title (if provided)
            description: New description (if provided)

        Raises:
            KeyError: If task ID doesn't exist
            ValueError: If validation fails
        """
        task = self.get_task_by_id(task_id)

        # Use the existing values if not provided
        new_title = title if title is not None else task.title
        new_description = description if description is not None else task.description

        # Validate title length
        if len(new_title) < 1 or len(new_title) > 200:
            raise ValueError("Task title must be between 1 and 200 characters")

        # Validate description length
        if new_description and len(new_description) > 1000:
            raise ValueError("Task description must be no more than 1000 characters")

        # Update the task
        task.title = new_title
        task.description = new_description

    def delete_task(self, task_id: int) -> None:
        """Remove a task from the collection.

        Args:
            task_id: ID of task to delete

        Raises:
            KeyError: If task ID doesn't exist
        """
        task = self.get_task_by_id(task_id)
        self._tasks.remove(task)

    def mark_task_complete(self, task_id: int) -> None:
        """Mark a task as completed.

        Args:
            task_id: ID of task to mark complete

        Raises:
            KeyError: If task ID doesn't exist
        """
        task = self.get_task_by_id(task_id)
        task.completed = True

    def mark_task_incomplete(self, task_id: int) -> None:
        """Mark a task as incomplete.

        Args:
            task_id: ID of task to mark incomplete

        Raises:
            KeyError: If task ID doesn't exist
        """
        task = self.get_task_by_id(task_id)
        task.completed = False

    def get_next_id(self) -> int:
        """Get the next available task ID.

        Returns:
            int: Next available ID
        """
        return self._next_id