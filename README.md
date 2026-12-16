# ✅ Todo List App

A beginner-friendly to-do list app with a command-line interface and a desktop interface built with Python. Tasks are saved locally in a `tasks.json` file so your list persists between sessions — no database or application dependencies.

> Built to practice **file I/O**, **JSON handling**, **modular functions**, and **unit testing with pytest**.

---

## 🖥️ Demo

```
=== To-Do List CLI ===

1. Add task
2. View tasks
3. Mark task as complete
4. Delete task
5. Exit

Enter choice: 2

--- Your Tasks ---
1. [ ] Buy groceries
2. [x] Read a book
3. [ ] Clean room
```

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/todo-cli.git
cd todo-cli
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

> Only `pytest` is needed — for running tests. The app itself uses only the Python standard library.

### 3. Run the app

```bash
python Todo.py
```

### 4. Open the desktop interface

```bash
python TodoGUI.py
```

The desktop interface uses Tkinter, which is included with many Python installations. If Python reports that `tkinter` is missing, install or select a Python distribution that includes Tcl/Tk.

The five numbered action buttons are visible when the GUI opens; click a number to run that action. Enter a task title before choosing **1**, or select a task before choosing **3** or **4**.

---

## 🧩 Features

- ➕ Add tasks by name
- 📋 View all tasks with status (`[ ]` pending / `[x]` done)
- ✅ Mark tasks as complete by ID
- 🗑️ Delete tasks by ID
- 💾 Auto-saves to `tasks.json` (persistent across sessions)
- ❌ Graceful error messages for invalid task IDs
- 🖥️ Desktop interface with visible numbered buttons for the five CLI actions

---

## 📁 Project Structure

```
todo-cli/
├── Todo.py            # All core logic + CLI menu
├── TodoGUI.py         # Tkinter desktop interface
├── test_todo.py       # Pytest test suite (8 tests)
├── test_todo_gui.py   # Desktop interface action tests
├── requirements.txt   # pytest dependency
├── .gitignore         # Excludes tasks.json, cache, venv
└── README.md
```

---

## ⚙️ Core Functions

You can import and use these functions in your own scripts:

```python
from Todo import add_task, view_tasks, mark_complete, delete_task

add_task("Buy groceries")
add_task("Read a book")
view_tasks()
mark_complete(1)
delete_task(2)
```

| Function | Description |
|---|---|
| `add_task(title)` | Adds a new task |
| `view_tasks()` | Prints all tasks with status |
| `mark_complete(task_id)` | Marks a task done by ID |
| `delete_task(task_id)` | Removes a task by ID |
| `load_tasks()` | Reads from `tasks.json` |
| `save_tasks(tasks)` | Writes to `tasks.json` |

---

## 🧪 Running Tests

```bash
pytest -v
```

The tests cover the command-line functions and desktop interface actions. **Warning:** tests in `test_todo.py` delete `tasks.json` in the current working directory before and after each test. Back up task data or run tests from a temporary working directory.

---

## 💾 Data Storage Format

```json
[
  { "id": 1, "title": "Buy groceries", "completed": false },
  { "id": 2, "title": "Read a book",   "completed": true  }
]
```

---

## 🛠️ Potential Improvements

- [ ] Recalculate IDs after deletion to avoid gaps
- [ ] Add due dates and priority levels
- [ ] Filter/search tasks by keyword
- [ ] Colorized output using `rich` or `colorama`
- [ ] Export tasks to CSV or Markdown

---

## 📄 License

MIT — free to use, fork, and build on.

---

*Made with Python 🐍 | Tested with pytest ✅*
