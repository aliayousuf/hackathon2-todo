"""Unit tests for Task model."""

import pytest
from datetime import datetime
from todo.models import Task


def test_task_creation_with_required_fields():
    """Test creating a task with required fields."""
    task = Task(id=1, title="Test Task")
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.completed is False
    assert task.description is None
    assert isinstance(task.created_at, datetime)


def test_task_creation_with_all_fields():
    """Test creating a task with all fields."""
    now = datetime.now()
    task = Task(id=1, title="Test Task", description="Test Description", completed=True, created_at=now)
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed is True
    assert task.created_at == now


def test_task_title_validation_min_length():
    """Test that task title must be at least 1 character."""
    with pytest.raises(ValueError, match="Task title must be at least 1 character"):
        Task(id=1, title="")


def test_task_title_validation_max_length():
    """Test that task title must not exceed 200 characters."""
    long_title = "a" * 201
    with pytest.raises(ValueError, match="Task title must be no more than 200 characters"):
        Task(id=1, title=long_title)


def test_task_description_validation():
    """Test that task description must not exceed 1000 characters."""
    long_description = "a" * 1001
    with pytest.raises(ValueError, match="Task description must be no more than 1000 characters"):
        Task(id=1, title="Test Task", description=long_description)


def test_task_title_within_valid_range():
    """Test that task title with valid length works."""
    valid_title = "a" * 200  # Maximum allowed length
    task = Task(id=1, title=valid_title)
    assert task.title == valid_title

    short_title = "a"  # Minimum allowed length
    task = Task(id=2, title=short_title)
    assert task.title == short_title