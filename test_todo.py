import pytest
import Todo
from Todo import add_task, view_tasks, mark_complete, delete_task, load_tasks, save_tasks


@pytest.fixture(autouse=True)
def clean_tasks(tmp_path, monkeypatch):
    test_tasks_file = tmp_path / "test_tasks.json"
    test_last_id_file = tmp_path / "test_last_id.txt"

    monkeypatch.setattr(Todo, "TASKS_FILE", str(test_tasks_file))
    monkeypatch.setattr(Todo, "LAST_ID_FILE", str(test_last_id_file))

def test_add_task():
    Todo.Todo.add_task("Buy groceries")
    tasks = Todo.Todo.load_tasks()


    assert len(tasks) == 1
    assert tasks[0]["title"] == "Buy groceries"
    assert tasks[0]["completed"] is False
    assert tasks[0]["id"] == 1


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
    Todo.Todo.mark_complete(99)
    output = capsys.readouterr().out


    assert "not found" in output


def test_delete_task():
    Todo.Todo.add_task("Clean room")
    Todo.Todo.delete_task(1)
    tasks = Todo.Todo.load_tasks()

    # add deliberate error for jenkins test
    assert len(tasks) != 0


def test_delete_task_invalid_id(capsys):
    Todo.Todo.delete_task(99)
    output = capsys.readouterr().out


    assert "not found" in output


def test_multiple_tasks():
    Todo.add_task("Task A")
    Todo.add_task("Task B")
    Todo.add_task("Task C")

    tasks = Todo.load_tasks()

    assert len(tasks) == 3


def test_duplicate_ids():
    Todo.add_task("Task A")
    Todo.add_task("Task B")
    Todo.add_task("Task C")
    Todo.delete_task(2)
    Todo.add_task("Task D")

    tasks = Todo.load_tasks()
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
def test_task_id_not_reused_after_delete():
    Todo.add_task("Task A")
    Todo.add_task("Task B")
    Todo.delete_task(1)
    Todo.add_task("Task C")

    tasks = Todo.load_tasks()

    assert [task["id"] for task in tasks] == [2, 3]


def test_id_persists_after_restart():
    with open(Todo.LAST_ID_FILE, "w") as f:
        f.write("10")

    Todo.add_task("Task A")
    tasks = Todo.load_tasks()

    assert tasks[0]["id"] == 11

    Todo.add_task("Task B")
    tasks = Todo.load_tasks()

    assert tasks[1]["id"] == 12


def test_restore_from_backup():
    add_task("Task A")
    add_task("Task B")          # la sauvegarde contient Task A
    with open(Todo.TASKS_FILE, "w") as f:
        f.write("{fichier abime")
    assert load_tasks()[0]["title"] == "Task A"