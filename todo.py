import json
import os
from datetime import datetime


FILE_NAME = "tasks.json"


def load_tasks():
    """Load tasks from JSON file. Return empty list if file does not exist or is invalid."""
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


def generate_new_id(tasks):
    """Generate a unique ID for a new task."""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def create_task(tasks):
    """Create a new task."""
    title = input("Task title: ").strip()

    if not title:
        print("Title cannot be empty.")
        return

    description = input("Description (optional): ").strip()

    task = {
        "id": generate_new_id(tasks),
        "title": title,
        "description": description,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f'Task "{title}" created successfully!')


def list_tasks(tasks):
    """List all tasks."""
    if not tasks:
        print("No tasks found.")
        return

    print("\n=== TASK LIST ===")
    for task in tasks:
        status = "✅ Done" if task["completed"] else "⏳ Pending"
        print(f'ID: {task["id"]} | {status}')
        print(f'Title: {task["title"]}')
        if task["description"]:
            print(f'Description: {task["description"]}')
        print(f'Created at: {task["created_at"]}')
        print("-" * 40)


def find_task_by_id(tasks, task_id):
    """Find task by ID. Return task dict or None."""
    return next((task for task in tasks if task["id"] == task_id), None)


def update_task(tasks):
    """Update a task title/description."""
    try:
        task_id = int(input("Enter task ID to edit: ").strip())
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    task = find_task_by_id(tasks, task_id)
    if not task:
        print("Task not found.")
        return

    print(f'Current title: {task["title"]}')
    new_title = input("New title (leave blank to keep current): ").strip()

    print(f'Current description: {task["description"]}')
    new_description = input("New description (leave blank to keep current): ").strip()

    if new_title:
        task["title"] = new_title
    if new_description:
        task["description"] = new_description

    save_tasks(tasks)
    print("Task updated successfully!")


def toggle_task_completion(tasks):
    """Mark task as complete/incomplete."""
    try:
        task_id = int(input("Enter task ID to toggle completion: ").strip())
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    task = find_task_by_id(tasks, task_id)
    if not task:
        print("Task not found.")
        return

    task["completed"] = not task["completed"]
    save_tasks(tasks)

    status = "completed" if task["completed"] else "pending"
    print(f'Task "{task["title"]}" marked as {status}.')


def delete_task(tasks):
    """Delete a task by ID."""
    try:
        task_id = int(input("Enter task ID to delete: ").strip())
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    task = find_task_by_id(tasks, task_id)
    if not task:
        print("Task not found.")
        return

    confirm = input(f'Are you sure you want to delete "{task["title"]}"? (y/n): ').strip().lower()
    if confirm != "y":
        print("Deletion cancelled.")
        return

    tasks.remove(task)
    save_tasks(tasks)
    print("Task deleted successfully!")


def show_menu():
    """Display the main menu."""
    print("\n=== TO-DO LIST (CRUD) ===")
    print("1. Create task")
    print("2. List tasks")
    print("3. Update task")
    print("4. Toggle task completion")
    print("5. Delete task")
    print("6. Exit")


def main():
    """Main application loop."""
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            create_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            toggle_task_completion(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose between 1 and 6.")


if __name__ == "__main__":
    main()