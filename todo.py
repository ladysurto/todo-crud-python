import json
import os
from datetime import datetime


FILE_NAME = "tasks.json"
VALID_PRIORITIES = {"high", "medium", "low"}
VALID_CATEGORIES = {"study", "work", "personal", "youtube"}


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


def find_task_by_id(tasks, task_id):
    """Find task by ID. Return task dict or None."""
    return next((task for task in tasks if task["id"] == task_id), None)


def normalize_priority(value):
    value = value.strip().lower()
    return value if value in VALID_PRIORITIES else None


def normalize_category(value):
    value = value.strip().lower()
    return value if value in VALID_CATEGORIES else None


def validate_due_date(value):
    """Validate date in YYYY-MM-DD format. Empty is allowed."""
    value = value.strip()
    if value == "":
        return ""
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return value
    except ValueError:
        return None


def create_task(tasks):
    """Create a new task with extra fields."""
    title = input("Task title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return

    description = input("Description (optional): ").strip()

    # Category
    print("Categories: study, work, personal, youtube")
    category_input = input("Category (default: personal): ").strip()
    if not category_input:
        category = "personal"
    else:
        category = normalize_category(category_input)
        if not category:
            print("Invalid category. Using default: personal")
            category = "personal"

    # Priority
    print("Priorities: high, medium, low")
    priority_input = input("Priority (default: medium): ").strip()
    if not priority_input:
        priority = "medium"
    else:
        priority = normalize_priority(priority_input)
        if not priority:
            print("Invalid priority. Using default: medium")
            priority = "medium"

    # Due date
    due_date_input = input("Due date YYYY-MM-DD (optional): ").strip()
    due_date = validate_due_date(due_date_input)
    if due_date is None:
        print("Invalid date format. Saving without due date.")
        due_date = ""

    task = {
        "id": generate_new_id(tasks),
        "title": title,
        "description": description,
        "category": category,
        "priority": priority,
        "due_date": due_date,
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
        status = "✅ Done" if task.get("completed") else "⏳ Pending"
        category = task.get("category", "personal")
        priority = task.get("priority", "medium")
        due_date = task.get("due_date", "")

        print(f'ID: {task["id"]} | {status}')
        print(f'Title: {task["title"]}')
        if task.get("description"):
            print(f'Description: {task["description"]}')
        print(f"Category: {category}")
        print(f"Priority: {priority}")
        print(f"Due date: {due_date if due_date else 'N/A'}")
        print(f'Created at: {task["created_at"]}')
        print("-" * 40)


def update_task(tasks):
    """Update task fields (title, description, category, priority, due date)."""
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
    if new_title:
        task["title"] = new_title

    print(f'Current description: {task.get("description", "")}')
    new_description = input("New description (leave blank to keep current): ").strip()
    if new_description:
        task["description"] = new_description

    print(f'Current category: {task.get("category", "personal")}')
    new_category = input("New category [study/work/personal/youtube] (leave blank to keep current): ").strip()
    if new_category:
        normalized = normalize_category(new_category)
        if normalized:
            task["category"] = normalized
        else:
            print("Invalid category. Keeping current value.")

    print(f'Current priority: {task.get("priority", "medium")}')
    new_priority = input("New priority [high/medium/low] (leave blank to keep current): ").strip()
    if new_priority:
        normalized = normalize_priority(new_priority)
        if normalized:
            task["priority"] = normalized
        else:
            print("Invalid priority. Keeping current value.")

    print(f'Current due date: {task.get("due_date", "") or "N/A"}')
    new_due_date = input("New due date YYYY-MM-DD (leave blank to keep current): ").strip()
    if new_due_date:
        validated = validate_due_date(new_due_date)
        if validated is not None:
            task["due_date"] = validated
        else:
            print("Invalid date format. Keeping current value.")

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


def list_tasks_by_filter(tasks):
    """List tasks filtered by category or priority."""
    print("\nFilter options:")
    print("1. By category")
    print("2. By priority")
    choice = input("Choose filter (1-2): ").strip()

    if choice == "1":
        category = input("Enter category [study/work/personal/youtube]: ").strip().lower()
        if category not in VALID_CATEGORIES:
            print("Invalid category.")
            return
        filtered = [t for t in tasks if t.get("category") == category]
        list_tasks(filtered)

    elif choice == "2":
        priority = input("Enter priority [high/medium/low]: ").strip().lower()
        if priority not in VALID_PRIORITIES:
            print("Invalid priority.")
            return
        filtered = [t for t in tasks if t.get("priority") == priority]
        list_tasks(filtered)

    else:
        print("Invalid option.")


def show_menu():
    """Display the main menu."""
    print("\n=== TO-DO LIST (CRUD+) ===")
    print("1. Create task")
    print("2. List tasks")
    print("3. Update task")
    print("4. Toggle task completion")
    print("5. Delete task")
    print("6. Filter tasks")
    print("7. Exit")


def main():
    """Main application loop."""
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()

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
            list_tasks_by_filter(tasks)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose between 1 and 7.")


if __name__ == "__main__":
    main()