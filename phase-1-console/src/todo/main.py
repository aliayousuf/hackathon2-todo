"""Main entry point for the todo application."""

import sys
from typing import NoReturn
from .manager import TaskManager
from .ui import (
    display_tasks,
    get_task_input,
    get_task_id_input,
    get_confirmation,
    display_menu,
    get_menu_choice
)


def main() -> NoReturn:
    """Main application loop."""
    task_manager = TaskManager()

    print("Welcome to the Todo Application!")
    print("Note: Data is stored in memory only and will be lost when the application exits.")

    try:
        while True:
            display_menu()
            choice = get_menu_choice()

            if choice == 1:
                # View Tasks
                tasks = task_manager.get_all_tasks()
                display_tasks(tasks)

            elif choice == 2:
                # Add Task
                try:
                    title, description = get_task_input()
                    task_id = task_manager.add_task(title, description or "")
                    print(f"Task added successfully with ID: {task_id}")
                except ValueError as e:
                    print(f"Error: {e}")

            elif choice == 3:
                # Update Task
                try:
                    task_id = get_task_id_input("Enter task ID to update: ")
                    task = task_manager.get_task_by_id(task_id)
                    print(f"Current task: {task.title}")
                    new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()

                    # Use current title if user pressed Enter
                    if new_title == "":
                        new_title = task.title

                    new_description = input(f"Enter new description (current: '{task.description or 'None'}', press Enter to keep current): ").strip()

                    # Use current description if user pressed Enter, or None if empty
                    if new_description == "":
                        new_description = task.description
                    elif new_description.lower() == "none":
                        new_description = None

                    task_manager.update_task(task_id, new_title, new_description)
                    print("Task updated successfully")
                except ValueError as e:
                    print(f"Error: {e}")
                except KeyError as e:
                    print(f"Error: {e}")

            elif choice == 4:
                # Delete Task
                try:
                    task_id = get_task_id_input("Enter task ID to delete: ")
                    task = task_manager.get_task_by_id(task_id)
                    print(f"Task to delete: {task.title}")
                    if get_confirmation("Are you sure you want to delete this task? (y/N): "):
                        task_manager.delete_task(task_id)
                        print("Task deleted successfully")
                    else:
                        print("Task deletion cancelled")
                except ValueError as e:
                    print(f"Error: {e}")
                except KeyError as e:
                    print(f"Error: {e}")

            elif choice == 5:
                # Mark Complete/Incomplete
                try:
                    task_id = get_task_id_input("Enter task ID: ")
                    task = task_manager.get_task_by_id(task_id)
                    current_status = "completed" if task.completed else "incomplete"
                    new_status = "incomplete" if task.completed else "completed"

                    print(f"Task: {task.title}")
                    print(f"Current status: {current_status}")

                    if get_confirmation(f"Mark as {new_status}? (y/N): "):
                        if task.completed:
                            task_manager.mark_task_incomplete(task_id)
                            print("Task marked as incomplete")
                        else:
                            task_manager.mark_task_complete(task_id)
                            print("Task marked as complete")
                    else:
                        print("Status change cancelled")
                except ValueError as e:
                    print(f"Error: {e}")
                except KeyError as e:
                    print(f"Error: {e}")

            elif choice == 6:
                # Exit
                print("Warning: All data is stored in memory and will be lost when the application exits.")
                if get_confirmation("Are you sure you want to exit? (y/N): "):
                    print("Goodbye!")
                    sys.exit(0)
                else:
                    print("Exit cancelled")

            else:
                print("Invalid choice. Please select an option between 1 and 6.")

    except KeyboardInterrupt:
        print("\n\nWarning: All data is stored in memory and will be lost when the application exits.")
        print("Application interrupted by user. Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()