"""Test fixtures for the todo application."""

import pytest
from todo.models import Task
from todo.manager import TaskManager


@pytest.fixture
def sample_task():
    """Create a sample task for testing."""
    return Task(id=1, title="Test Task", description="This is a test task")


@pytest.fixture
def task_manager():
    """Create a TaskManager instance for testing."""
    return TaskManager()


@pytest.fixture
def populated_task_manager():
    """Create a TaskManager with some tasks for testing."""
    manager = TaskManager()
    manager.add_task("Task 1", "First task")
    manager.add_task("Task 2", "Second task")
    manager.add_task("Task 3", "Third task")
    return manager