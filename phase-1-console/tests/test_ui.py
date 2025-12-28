"""Tests for UI functions."""

import pytest
from unittest.mock import patch
from io import StringIO
from todo.models import Task
from todo.ui import display_tasks, get_task_input, get_task_id_input, get_confirmation


def test_display_tasks_empty():
    """Test displaying an empty list of tasks."""
    tasks = []
    with patch('sys.stdout', new=StringIO()) as fake_out:
        display_tasks(tasks)
        output = fake_out.getvalue()
        assert "No tasks found" in output


def test_display_tasks_single_task():
    """Test displaying a single task."""
    tasks = [Task(id=1, title="Test Task", description="Test Description")]
    with patch('sys.stdout', new=StringIO()) as fake_out:
        display_tasks(tasks)
        output = fake_out.getvalue()
        assert "ID: 1" in output
        assert "Test Task" in output
        assert "Test Description" in output


def test_display_tasks_multiple_tasks():
    """Test displaying multiple tasks."""
    tasks = [
        Task(id=1, title="Task 1", completed=False),
        Task(id=2, title="Task 2", completed=True)
    ]
    with patch('sys.stdout', new=StringIO()) as fake_out:
        display_tasks(tasks)
        output = fake_out.getvalue()
        assert "ID: 1" in output
        assert "ID: 2" in output
        assert "Task 1" in output
        assert "Task 2" in output
        assert "❏" in output  # Incomplete task marker
        assert "✓" in output  # Complete task marker


def test_get_task_input_with_description():
    """Test getting task input with description."""
    with patch('builtins.input', side_effect=['Test Title', 'Test Description']):
        title, description = get_task_input()
        assert title == 'Test Title'
        assert description == 'Test Description'


def test_get_task_input_without_description():
    """Test getting task input without description."""
    with patch('builtins.input', side_effect=['Test Title', '']):
        title, description = get_task_input()
        assert title == 'Test Title'
        assert description is None


def test_get_task_id_input_valid():
    """Test getting valid task ID input."""
    with patch('builtins.input', return_value='123'):
        task_id = get_task_id_input()
        assert task_id == 123


def test_get_task_id_input_invalid():
    """Test getting invalid task ID input."""
    with patch('builtins.input', return_value='invalid'):
        with pytest.raises(ValueError, match="Invalid task ID. Please enter a number."):
            get_task_id_input()


def test_get_confirmation_yes():
    """Test confirmation with 'yes'."""
    with patch('builtins.input', return_value='yes'):
        result = get_confirmation()
        assert result is True


def test_get_confirmation_y():
    """Test confirmation with 'y'."""
    with patch('builtins.input', return_value='y'):
        result = get_confirmation()
        assert result is True


def test_get_confirmation_no():
    """Test confirmation with 'no'."""
    with patch('builtins.input', return_value='no'):
        result = get_confirmation()
        assert result is False


def test_get_confirmation_n():
    """Test confirmation with 'n'."""
    with patch('builtins.input', return_value='n'):
        result = get_confirmation()
        assert result is False


def test_get_confirmation_case_insensitive():
    """Test confirmation is case insensitive."""
    with patch('builtins.input', return_value='YES'):
        result = get_confirmation()
        assert result is True

    with patch('builtins.input', return_value='Y'):
        result = get_confirmation()
        assert result is True