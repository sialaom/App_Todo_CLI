from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace
from unittest.mock import Mock

import TodoGUI


def test_cli_runs_when_executed_directly():
    script = Path(__file__).with_name("Todo.py")
    result = subprocess.run(
        [sys.executable, str(script)],
        input="5\n",
        capture_output=True,
        text=True,
        timeout=10,
        check=True,
    )

    assert "=== To-Do List CLI ===" in result.stdout
    assert "Goodbye!" in result.stdout


class FakeEntry:
    def __init__(self, value=""):
        self.value = value
        self.focused = False

    def get(self):
        return self.value

    def delete(self, start, end):
        self.value = ""

    def focus_set(self):
        self.focused = True


class FakeListbox:
    def __init__(self, selection=()):
        self.selection = selection
        self.items = []

    def curselection(self):
        return self.selection

    def delete(self, start, end):
        self.items = []

    def insert(self, position, item):
        self.items.append(item)


def make_app():
    app = TodoGUI.TodoApp.__new__(TodoGUI.TodoApp)
    app.root = SimpleNamespace(destroy=Mock())
    app.tk = SimpleNamespace(END="end")
    app.entry = FakeEntry()
    app.task_list = FakeListbox()
    app.status_label = SimpleNamespace(config=Mock())
    app.messagebox = SimpleNamespace(
        showwarning=Mock(), askyesno=Mock(return_value=True)
    )
    app.tasks = []
    return app


def test_numbered_menu_offers_all_cli_actions():
    assert TodoGUI.TodoApp.ACTIONS == (
        "1. Add task",
        "2. View tasks",
        "3. Mark task as complete",
        "4. Delete task",
        "5. Exit",
    )


def test_numbered_choice_1_adds_task():
    app = make_app()
    app.add_task = Mock()

    app.run_action(1)

    app.add_task.assert_called_once_with()


def test_numbered_choice_2_views_tasks():
    app = make_app()
    app.refresh_tasks = Mock()

    app.run_action(2)

    app.refresh_tasks.assert_called_once_with()


def test_numbered_choice_3_marks_selected_task_complete():
    app = make_app()
    app.complete_selected_task = Mock()

    app.run_action(3)

    app.complete_selected_task.assert_called_once_with()


def test_numbered_choice_4_deletes_selected_task():
    app = make_app()
    app.delete_selected_task = Mock()

    app.run_action(4)

    app.delete_selected_task.assert_called_once_with()


def test_numbered_choice_5_exits_application():
    app = make_app()

    app.run_action(5)

    app.root.destroy.assert_called_once_with()


def test_invalid_numbered_choice_shows_warning():
    app = make_app()

    app.run_action(0)

    app.messagebox.showwarning.assert_called_once_with(
        "Invalid choice", "Choose an action numbered 1 to 5."
    )


def test_add_task_uses_existing_task_functions(monkeypatch):
    app = make_app()
    app.entry.value = "  Read a book  "
    refresh = Mock()
    app.refresh_tasks = refresh
    add_task = Mock()
    monkeypatch.setattr(TodoGUI.Todo, "add_task", add_task)

    app.add_task()

    add_task.assert_called_once_with("Read a book")
    assert app.entry.value == ""
    refresh.assert_called_once_with()


def test_add_task_rejects_empty_title():
    app = make_app()

    app.add_task()

    app.messagebox.showwarning.assert_called_once()
    assert app.entry.focused


def test_complete_selected_task_uses_selected_task_id(monkeypatch):
    app = make_app()
    app.tasks = [{"id": 8, "title": "Read a book", "completed": False}]
    app.task_list.selection = (0,)
    refresh = Mock()
    app.refresh_tasks = refresh
    mark_complete = Mock()
    monkeypatch.setattr(TodoGUI.Todo, "mark_complete", mark_complete)

    app.complete_selected_task()

    mark_complete.assert_called_once_with(8)
    refresh.assert_called_once_with()


def test_refresh_tasks_displays_saved_tasks(monkeypatch):
    app = make_app()
    monkeypatch.setattr(
        TodoGUI.Todo,
        "load_tasks",
        lambda: [{"id": 2, "title": "Call Sam", "completed": True}],
    )

    app.refresh_tasks()

    assert app.task_list.items == ["2. [x] Call Sam"]
    app.status_label.config.assert_called_once_with(
        text="1 Completed / 1 Total tasks"
    )


def test_refresh_tasks_displays_completed_and_total_counts(monkeypatch):
    tasks = [
        {"id": 1, "title": "Call Sam", "completed": False},
        {"id": 2, "title": "Read a book", "completed": True},
        {"id": 3, "title": "Clean room", "completed": False},
    ]
    monkeypatch.setattr(TodoGUI.Todo, "load_tasks", lambda: tasks)
    app = make_app()

    app.refresh_tasks()

    app.status_label.config.assert_called_once_with(
        text="1 Completed / 3 Total tasks"
    )


def test_delete_selected_task_requires_confirmation(monkeypatch):
    app = make_app()
    app.tasks = [{"id": 3, "title": "Clean room", "completed": False}]
    app.task_list.selection = (0,)
    app.messagebox.askyesno.return_value = False
    delete_task = Mock()
    monkeypatch.setattr(TodoGUI.Todo, "delete_task", delete_task)

    app.delete_selected_task()

    app.messagebox.askyesno.assert_called_once()
    delete_task.assert_not_called()


def test_delete_selected_task_deletes_after_confirmation(monkeypatch):
    app = make_app()
    app.tasks = [{"id": 3, "title": "Clean room", "completed": False}]
    app.task_list.selection = (0,)
    refresh = Mock()
    app.refresh_tasks = refresh
    delete_task = Mock()
    monkeypatch.setattr(TodoGUI.Todo, "delete_task", delete_task)

    app.delete_selected_task()

    delete_task.assert_called_once_with(3)
    refresh.assert_called_once_with()


def test_show_welcome_message_updates_status_label():
    app = make_app()
    app.tasks = [{"id": 1, "title": "Test", "completed": False}]

    app.show_welcome_message()

    app.status_label.config.assert_called_once_with(
        text=f"{TodoGUI.TodoApp.WELCOME_MESSAGE} (1 task(s))"
    )
