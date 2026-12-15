
import json
import os
import shutil

TASKS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")
LAST_ID_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "last_id.txt")


def _read_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, ValueError):
        return None


def load_tasks():
    tasks = _read_json(TASKS_FILE)

    if tasks is not None:
        return tasks

    backup = _read_json(TASKS_FILE + ".bak")

    if backup is not None:
        print("Fichier principal absent ou abîmé : sauvegarde utilisée.")
        return backup

    if os.path.exists(TASKS_FILE):
        raise RuntimeError(f"Fichier illisible : {TASKS_FILE}")

    return []


def save_tasks(tasks):
    if _read_json(TASKS_FILE) is not None:
        shutil.copy2(TASKS_FILE, TASKS_FILE + ".bak")

    tmp = TASKS_FILE + ".tmp"

    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)
        f.flush()
        os.fsync(f.fileno())

    os.replace(tmp, TASKS_FILE)


def get_last_id():
    try:
        with open(LAST_ID_FILE, "r", encoding="utf-8") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        tasks = load_tasks()
        return max((task["id"] for task in tasks), default=0)


def save_last_id(task_id):
    with open(LAST_ID_FILE, "w", encoding="utf-8") as f:
        f.write(str(task_id))


def add_task(title):
    tasks = load_tasks()

    last_id = get_last_id()
    max_task_id = max((task["id"] for task in tasks), default=0)

    new_id = max(last_id, max_task_id) + 1

    task = {
        "id": new_id,
        "title": title,
        "completed": False
    }

    save_last_id(new_id)

    tasks.append(task)
    save_tasks(tasks)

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
