
import pytest
import os
from Todo import add_task, view_tasks, mark_complete, delete_task, load_tasks

TASKS_FILE = "tasks.json"
LAST_ID_FILE = "last_id.txt"


@pytest.fixture(autouse=True)
def clean_tasks():
    for file in [TASKS_FILE, LAST_ID_FILE]:
        if os.path.exists(file):
            os.remove(file)

    yield

    for file in [TASKS_FILE, LAST_ID_FILE]:
        if os.path.exists(file):
            os.remove(file)


def test_add_task():
    add_task("Buy groceries")
    tasks = load_tasks()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Buy groceries"
    assert tasks[0]["completed"] == False
    assert tasks[0]["id"] == 1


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


test
def test_task_id_not_reused_after_delete():
    add_task("Task A")
    add_task("Task B")
    delete_task(1)
    add_task("Task C")

    tasks = load_tasks()

    assert len(tasks) == 2
    assert tasks[0]["id"] == 2
    assert tasks[1]["id"] == 3

 main
