
import pytest
import Todo

from Todo import (
    add_task,
    view_tasks,
    mark_complete,
    delete_task,
    load_tasks,
    save_tasks,
)

from pathlib import Path
import subprocess
import sys


@pytest.fixture(autouse=True)
def isolated_tasks(tmp_path, monkeypatch):
    # Utiliser un fichier temporaire pour protéger les vraies données
    monkeypatch.setattr(
        Todo, "TASKS_FILE", str(tmp_path / "tasks.json")
    )


def test_add_task():
    Todo.add_task("Buy groceries")
    tasks = Todo.load_tasks()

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


def test_multiple_tasks():
    add_task("Task A")
    add_task("Task B")
    add_task("Task C")

    tasks = load_tasks()

    assert len(tasks) == 3


def test_restore_from_backup():
    add_task("Task A")
    add_task("Task B")

    with open(Todo.TASKS_FILE, "w", encoding="utf-8") as f:
        f.write("{fichier abime")

    assert load_tasks()[0]["title"] == "Task A"


def test_cli_add_task_displays_another_task_message(tmp_path):
    script = Path(__file__).with_name("Todo.py")

    result = subprocess.run(
        [sys.executable, str(script)],
        input="1\nggg\n5\n",
        capture_output=True,
        text=True,
        timeout=10,
        check=True,
    )

    assert "Task added: ggg" in result.stdout
    assert "Vous pouvez ajouter une autre tâche." in result.stdout
