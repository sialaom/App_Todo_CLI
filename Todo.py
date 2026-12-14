
import json
import os

TASKS_FILE = "tasks.json"
LAST_ID_FILE = "last_id.txt"


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(title):
    tasks = load_tasks()

    last_id = 0

    if os.path.exists(LAST_ID_FILE):
        with open(LAST_ID_FILE, "r") as f:
            content = f.read().strip()
            if content:
                last_id = int(content)

    new_id = last_id + 1

    task = {
test
        "id": new_id,

        "id": max((t["id"] for t in tasks), default=0) + 1,
 main
        "title": title,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    with open(LAST_ID_FILE, "w") as f:
        f.write(str(new_id))

    print(f"Task added: {title}")


def view_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Your Tasks ---")

    for task in tasks:
        status = "[x]" if task["completed"] else "[ ]"
        print(f"{task['id']}. {status} {task['title']}")

    print()


def mark_complete(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print(f"Task {task_id} marked as complete.")
            return

    print(f"Task {task_id} not found.")


def delete_task(task_id):
    tasks = load_tasks()

    new_tasks = [t for t in tasks if t["id"] != task_id]

    if len(new_tasks) == len(tasks):
        print(f"Task {task_id} not found.")
        return

    save_tasks(new_tasks)
    print(f"Task {task_id} deleted.")


def main():
    print("=== To-Do List CLI ===")

    while True:
        print("\n1. Add task")
        print("2. View tasks")
        print("3. Mark task as complete")
        print("4. Delete task")
        print("5. Exit")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            title = input("Enter task title: ").strip()
            if title:
                add_task(title)

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            view_tasks()
            try:
                task_id = int(input("Enter task ID to mark complete: "))
                mark_complete(task_id)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            view_tasks()
            try:
                task_id = int(input("Enter task ID to delete: "))
                delete_task(task_id)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
