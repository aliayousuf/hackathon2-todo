"""UI functions for the todo application."""

from typing import Optional
from .models import Task
from .manager import TaskManager


def display_tasks(tasks: list[Task]) -> None:
    """Display all tasks in a formatted way.

    Args:
        tasks: List of tasks to display
    """
    if not tasks:
        print("No tasks found")
        return

    print("\n--- Tasks ---")
    for task in tasks:
        status = "✓" if task.completed else "❏"
        timestamp = task.created_at.strftime("%Y-%m-%d %H:%M:%S") if task.created_at else "Unknown"
        print(f"ID: {task.id} | {status} | Title: {task.title} | Created: {timestamp}")
        if task.description:
            print(f"  Description: {task.description}")
    print("--- End Tasks ---\n")


def get_task_input() -> tuple[str, Optional[str]]:
    """Get task input from user.

    Returns:
        tuple: (title, description) entered by the user
    """
    title = input("Enter task title: ").strip()
    description_input = input("Enter task description (optional, press Enter to skip): ").strip()
    description = description_input if description_input else None
    return title, description


def get_task_id_input(prompt: str = "Enter task ID: ") -> int:
    """Get task ID input from user.

    Args:
        prompt: Prompt message to display

    Returns:
        int: Task ID entered by the user

    Raises:
        ValueError: If input is not a valid integer
    """
    user_input = input(prompt).strip()
    try:
        return int(user_input)
    except ValueError:
        raise ValueError("Invalid task ID. Please enter a number.")


def get_confirmation(prompt: str = "Are you sure? (y/N): ") -> bool:
    """Get confirmation from user.

    Args:
        prompt: Confirmation prompt message

    Returns:
        bool: True if user confirmed, False otherwise
    """
    response = input(prompt).strip().lower()
    return response in ['y', 'yes']


def display_menu() -> None:
    """Display the main menu options."""
    print("\n--- Todo Application ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete/Incomplete")
    print("6. Exit")
    print("------------------------")


def get_menu_choice() -> int:
    """Get menu choice from user.

    Returns:
        int: Menu choice (1-6)
    """
    try:
        choice = int(input("Select an option (1-6): ").strip())
        if 1 <= choice <= 6:
            return choice
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
            return 0
    except ValueError:
        print("Invalid input. Please enter a number.")
        return 0