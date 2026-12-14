import pytest
import os
import json
from Todo import add_task, view_tasks, mark_complete, delete_task, load_tasks, save_tasks

TASKS_FILE = "tasks.json"


@pytest.fixture(autouse=True)
def clean_tasks():
    # Nettoyage AVANT chaque test pour garantir l'isolation
    if os.path.exists(TASKS_FILE):
        os.remove(TASKS_FILE)
    yield
    # tasks.json est conservé après pytest (plus de suppression post-test)


def test_add_task():
    add_task("Buy groceries")
    tasks = load_tasks()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Buy groceries"
    assert tasks[0]["completed"] == False


def test_view_tasks_empty(capsys):
    view_tasks()
    output = capsys.readouterr().out
    assert "No tasks found." in output


def test_view_tasks_with_tasks(capsys):
    add_task("Do laundry")
    view_tasks()
    output = capsys.readouterr().out
    assert "Do laundry" in output


def test_mark_complete():
    add_task("Read book")
    mark_complete(1)
    tasks = load_tasks()
    assert tasks[0]["completed"] == True


def test_mark_complete_invalid_id(capsys):
    mark_complete(99)
    output = capsys.readouterr().out
    assert "not found" in output


def test_delete_task():
    add_task("Clean room")
    delete_task(1)
    tasks = load_tasks()
    assert len(tasks) == 0


def test_delete_task_invalid_id(capsys):
    delete_task(99)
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
    assert len(tasks) == 3


def test_add_task_after_delete_keeps_unique_ids():
    # Regression: IDs must stay unique even after deletions.
    add_task("Task A")      # id = 1
    add_task("Task B")      # id = 2
    delete_task(1)          # reste: [Task B (id=2)]
    add_task("Task C")      # doit recevoir id = 3 (pas 2)
    tasks = load_tasks()
    ids = [t["id"] for t in tasks]
    assert len(ids) == len(set(ids)), f"IDs en double détectés : {ids}"
    assert len(tasks) == 2
    assert {t["title"] for t in tasks} == {"Task B", "Task C"}

    # Supprimer un ID ne doit enlever qu'une seule tâche
    delete_task(2)
    tasks = load_tasks()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Task C"
 
    assert len(tasks) == 3          # makes sure that all tasks are added correctly
