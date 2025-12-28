"""Unit tests for TaskManager."""

import pytest
from todo.models import Task
from todo.manager import TaskManager


def test_get_all_tasks_empty():
    """Test getting all tasks when there are no tasks."""
    manager = TaskManager()
    tasks = manager.get_all_tasks()
    assert tasks == []
    assert len(tasks) == 0


def test_get_all_tasks_with_tasks():
    """Test getting all tasks when there are tasks."""
    manager = TaskManager()
    task_id1 = manager.add_task("Task 1", "Description 1")
    task_id2 = manager.add_task("Task 2", "Description 2")

    tasks = manager.get_all_tasks()

    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[0].title == "Task 1"
    assert tasks[0].description == "Description 1"
    assert tasks[1].id == 2
    assert tasks[1].title == "Task 2"
    assert tasks[1].description == "Description 2"


def test_add_task_creates_task():
    """Test that adding a task creates it correctly."""
    manager = TaskManager()
    task_id = manager.add_task("Test Task", "Test Description")

    assert task_id == 1
    tasks = manager.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == 1
    assert tasks[0].title == "Test Task"
    assert tasks[0].description == "Test Description"
    assert tasks[0].completed is False


def test_add_task_without_description():
    """Test that adding a task without description works."""
    manager = TaskManager()
    task_id = manager.add_task("Test Task")

    assert task_id == 1
    tasks = manager.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "Test Task"
    assert tasks[0].description is None


def test_add_task_title_validation():
    """Test that adding a task validates title length."""
    manager = TaskManager()

    # Test empty title
    with pytest.raises(ValueError, match="Task title must be between 1 and 200 characters"):
        manager.add_task("")

    # Test too long title
    with pytest.raises(ValueError, match="Task title must be between 1 and 200 characters"):
        manager.add_task("a" * 201)


def test_add_task_description_validation():
    """Test that adding a task validates description length."""
    manager = TaskManager()

    # Test too long description
    with pytest.raises(ValueError, match="Task description must be no more than 1000 characters"):
        manager.add_task("Test Task", "a" * 1001)


def test_get_task_by_id_exists():
    """Test getting a task that exists."""
    manager = TaskManager()
    task_id = manager.add_task("Test Task")

    task = manager.get_task_by_id(task_id)
    assert task.id == 1
    assert task.title == "Test Task"


def test_get_task_by_id_not_exists():
    """Test getting a task that doesn't exist."""
    manager = TaskManager()

    with pytest.raises(KeyError, match="Task with ID 1 not found"):
        manager.get_task_by_id(1)


def test_update_task():
    """Test updating a task."""
    manager = TaskManager()
    task_id = manager.add_task("Old Title", "Old Description")

    manager.update_task(task_id, "New Title", "New Description")

    task = manager.get_task_by_id(task_id)
    assert task.title == "New Title"
    assert task.description == "New Description"


def test_update_task_partial():
    """Test updating only title or description."""
    manager = TaskManager()
    task_id = manager.add_task("Old Title", "Old Description")

    # Update only title
    manager.update_task(task_id, title="New Title")
    task = manager.get_task_by_id(task_id)
    assert task.title == "New Title"
    assert task.description == "Old Description"

    # Update only description
    manager.update_task(task_id, description="New Description")
    task = manager.get_task_by_id(task_id)
    assert task.title == "New Title"
    assert task.description == "New Description"


def test_update_task_validation():
    """Test that updating a task validates input."""
    manager = TaskManager()
    task_id = manager.add_task("Test Title")

    # Test too long title
    with pytest.raises(ValueError, match="Task title must be between 1 and 200 characters"):
        manager.update_task(task_id, "a" * 201)

    # Test too long description
    with pytest.raises(ValueError, match="Task description must be no more than 1000 characters"):
        manager.update_task(task_id, description="a" * 1001)


def test_delete_task():
    """Test deleting a task."""
    manager = TaskManager()
    task_id = manager.add_task("Test Task")

    manager.delete_task(task_id)

    tasks = manager.get_all_tasks()
    assert len(tasks) == 0

    with pytest.raises(KeyError):
        manager.get_task_by_id(task_id)


def test_delete_task_not_exists():
    """Test deleting a task that doesn't exist."""
    manager = TaskManager()

    with pytest.raises(KeyError, match="Task with ID 1 not found"):
        manager.delete_task(1)


def test_mark_task_complete():
    """Test marking a task as complete."""
    manager = TaskManager()
    task_id = manager.add_task("Test Task")

    task = manager.get_task_by_id(task_id)
    assert task.completed is False

    manager.mark_task_complete(task_id)

    task = manager.get_task_by_id(task_id)
    assert task.completed is True


def test_mark_task_incomplete():
    """Test marking a task as incomplete."""
    manager = TaskManager()
    task_id = manager.add_task("Test Task")

    manager.mark_task_complete(task_id)
    task = manager.get_task_by_id(task_id)
    assert task.completed is True

    manager.mark_task_incomplete(task_id)

    task = manager.get_task_by_id(task_id)
    assert task.completed is False


def test_mark_task_status_not_exists():
    """Test marking a task that doesn't exist."""
    manager = TaskManager()

    with pytest.raises(KeyError, match="Task with ID 1 not found"):
        manager.mark_task_complete(1)

    with pytest.raises(KeyError, match="Task with ID 1 not found"):
        manager.mark_task_incomplete(1)


def test_get_next_id():
    """Test getting the next available ID."""
    manager = TaskManager()

    assert manager.get_next_id() == 1

    manager.add_task("Test Task 1")
    assert manager.get_next_id() == 2

    manager.add_task("Test Task 2")
    assert manager.get_next_id() == 3