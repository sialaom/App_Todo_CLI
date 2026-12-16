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
import os
import json

from Todo import add_task, view_tasks, mark_complete, delete_task, load_tasks, save_task

TASKS_FILE = "tasks.json"


@pytest.fixture(autouse=True)
def isolated_tasks(tmp_path, monkeypatch):
    # Utiliser un fichier temporaire pour protéger les vraies données
    monkeypatch.setattr(
        Todo, "TASKS_FILE", str(tmp_path / "tasks.json")
    )
def clean_tasks(monkeypatch, tmp_path):
    test_file = tmp_path / "test_tasks.json"
    monkeypatch.setattr("Todo.TASKS_FILE", str(test_file)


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

def test_add_task_after_deleting_one():
    # Ajouter 3 tâches
    add_task("Task 1")
    add_task("Task 2")
    add_task("Task 3")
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
    # Supprimer la deuxième tâche
    delete_task(2)

    # Ajouter une quatrième tâche
    add_task("Task 4")

    tasks = load_tasks()

    # Vérifier le nombre de tâches
    assert len(tasks) == 3

    # Vérifier que les IDs sont uniques
    ids = [task["id"] for task in tasks]
    assert len(ids) == len(set(ids))

    # Vérifier les IDs attendus
    assert ids == [1, 3, 4]

    # Vérifier les titres
    assert [task["title"] for task in tasks] == [
        "Task 1", "Task 3", "Task 4"
    ]

def test_completed_tasks_counter(app):
    # Ajouter trois tâches
    app.add_task()
    app.add_task()
    app.add_task()

    # Marquer une tâche comme terminée
    app.tasks[0]["completed"] = True
    app.refresh_tasks()

    # Vérifier le compteur
    assert app.status_label.cget("text") == "1 Completed / 3 Total tasks"

# Testing automatic GitHub Actions execution

