import Todo
import pytest
import os
import json
from Todo import add_task, view_tasks, mark_complete, delete_task, load_tasks, save_tasks

TASKS_FILE = "tasks.json"


@pytest.fixture(autouse=True)
def clean_tasks(tmp_path, monkeypatch):
    # Les tests utilisent un fichier temporaire, jamais le vrai tasks.json
    monkeypatch.setattr(Todo, "TASKS_FILE", str(tmp_path / "tasks.json"))
    yield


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


def test_multiple_tasks():
    add_task("Task A")
    add_task("Task B")
    add_task("Task C")
    tasks = load_tasks()
    assert len(tasks) == 3


def test_delete_middle_task_keeps_correct_tasks():
    add_task("Task A")
    add_task("Task B")
    add_task("Task C")
    delete_task(2)
    tasks = load_tasks()
    assert len(tasks) == 2
    assert [t["title"] for t in tasks] == ["Task A", "Task C"]
    assert [t["id"] for t in tasks] == [1, 3]


def test_ids_unique_after_delete():
    add_task("Task A")
    add_task("Task B")
    add_task("Task C")
    delete_task(2)
    add_task("Task D")
    tasks = load_tasks()
    ids = [t["id"] for t in tasks]
    assert len(ids) == len(set(ids)), f"IDs dupliqués : {ids}"
    assert ids == [1, 3, 4]


def test_mark_complete_after_delete():
    add_task("Task A")
    add_task("Task B")
    add_task("Task C")
    delete_task(2)
    add_task("Task D")
    mark_complete(4)
    tasks = load_tasks()
    completed = [t["title"] for t in tasks if t["completed"]]
    assert completed == ["Task D"]