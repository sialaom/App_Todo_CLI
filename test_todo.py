import pytest
import Todo
from Todo import add_task, view_tasks, mark_complete, delete_task, load_tasks


@pytest.fixture(autouse=True)
def clean_tasks(monkeypatch, tmp_path):
    test_file = tmp_path / "test_tasks.json"
    monkeypatch.setattr("Todo.TASKS_FILE", str(test_file))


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

    assert tasks == []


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
    add_task("Task 1")
    add_task("Task 2")
    add_task("Task 3")

    delete_task(2)




def test_invalid_choice_message(monkeypatch, capsys):
    inputs = iter(["8", "5"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    Todo.main()

    output = capsys.readouterr().out

    assert "Choix invalide : choisissez un nombre entre 1 et 5" in output
    assert "Goodbye!" in output


    # Ajouter une quatrième tâche

    add_task("Task 4")

    tasks = load_tasks()
    ids = [task["id"] for task in tasks]

    assert ids == [1, 3, 4]
    assert len(ids) == len(set(ids))




    # Vérifier le nombre de tâches

def test_duplicate_ids():
    Todo.add_task("Task A")
    Todo.add_task("Task B")
    Todo.add_task("Task C")
    Todo.delete_task(2)
    Todo.add_task("Task D")

    tasks = Todo.load_tasks()
    task_ids = [task["id"] for task in tasks]

    assert len(task_ids) == len(set(task_ids))


def test_multiple_tasks_from_imported_functions():
    add_task("Task A")
    add_task("Task B")
    add_task("Task C")
    tasks = load_tasks()

    assert len(tasks) == 3


def test_load_tasks_rejects_malformed_json():
    add_task("Task A")
    with open(Todo.TASKS_FILE, "w") as f:
        f.write("{malformed json")

    with pytest.raises(RuntimeError, match="Fichier illisible"):
        load_tasks()


def test_task_id_not_reused_after_delete():
    Todo.add_task("Task A")
    Todo.add_task("Task B")
    Todo.delete_task(1)
    Todo.add_task("Task C")

    tasks = Todo.load_tasks()

    assert [task["id"] for task in tasks] == [2, 3]


def test_id_increments_after_reloading_tasks():
    Todo.add_task("Task A")
    Todo.load_tasks()
    Todo.add_task("Task B")
    tasks = Todo.load_tasks()

    assert [task["id"] for task in tasks] == [1, 2]


def test_restore_from_backup():
    add_task("Task A")
    add_task("Task B")
    with open(Todo.TASKS_FILE, "w") as f:
        f.write("{malformed json")

    tasks = load_tasks()

    assert [task["id"] for task in tasks] == [1]
    assert [task["title"] for task in tasks] == ["Task A"]
