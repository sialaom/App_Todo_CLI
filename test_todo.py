
import pytest
import Todo
from Todo import add_task, view_tasks, mark_complete, delete_task, load_tasks, save_tasks

TASKS_FILE = "tasks.json"


"""@pytest.fixture(autouse=True)
def clean_tasks():
    if os.path.exists(TASKS_FILE):
        os.remove(TASKS_FILE)
    yield
    if os.path.exists(TASKS_FILE):
        os.remove(TASKS_FILE)"""
@pytest.fixture(autouse=True)
def isolated_tasks(tmp_path, monkeypatch):
    # Les tests utilisent un fichier temporaire : vos vraies données sont intactes
    monkeypatch.setattr(Todo, "TASKS_FILE", str(tmp_path / "tasks.json"))

@pytest.fixture(autouse=True)
def clean_tasks():
    if os.path.exists(TASKS_FILE):
        os.remove(TASKS_FILE)
    yield

def test_add_task():
    Todo.add_task("Buy groceries")
    tasks = Todo.load_tasks()

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Buy groceries"
    assert tasks[0]["completed"] is False
    assert tasks[0]["id"] == 1

def test_add_task_after_deletion():
    add_task("Task A")
    add_task("Task B")
    add_task("Task C")

    delete_task(2)
    add_task("Task D")

    tasks = load_tasks()

    assert len(tasks) == 3
    assert [task["id"] for task in tasks] == [1, 3, 3]



def test_view_tasks_empty(capsys):
    Todo.view_tasks()
    output = capsys.readouterr().out

    assert "No tasks found." in output


def test_view_tasks_with_tasks(capsys):
    Todo.add_task("Do laundry")
    Todo.view_tasks()
    output = capsys.readouterr().out

    assert "Do laundry" in output


def test_mark_complete():
    Todo.add_task("Read book")
    Todo.mark_complete(1)
    tasks = Todo.load_tasks()

    assert tasks[0]["completed"] is True


def test_mark_complete_invalid_id(capsys):
    Todo.mark_complete(99)
    output = capsys.readouterr().out

    assert "not found" in output


def test_delete_task():
    Todo.add_task("Clean room")
    Todo.delete_task(1)
    tasks = Todo.load_tasks()

    assert len(tasks) == 0


def test_delete_task_invalid_id(capsys):
    Todo.delete_task(99)
    output = capsys.readouterr().out

    assert "not found" in output


def test_duplicate_ids():
    add_task("Task A")
    add_task("Task B")
    add_task("Task C")
    delete_task(2)

    add_task("Task D")

    tasks = load_tasks()
    task_ids = [task["id"] for task in tasks]
    assert len(task_ids) == len(set(task_ids))


def test_multiple_tasks():
    add_task("Task A")
    add_task("Task B")
    add_task("Task C")
    tasks = load_tasks()
    assert len(tasks) == 3          # makes sure that all tasks are added correctly


def test_restore_from_backup():
    add_task("Task A")
    add_task("Task B")          # la sauvegarde contient Task A
    with open(Todo.TASKS_FILE, "w") as f:
        f.write("{fichier abime")
    assert load_tasks()[0]["title"] == "Task A"