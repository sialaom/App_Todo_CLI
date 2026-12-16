import Todo


class TodoApp:
    BASE_WIDTH = 520
    BASE_HEIGHT = 440
    WELCOME_MESSAGE = "Bienvenue dans votre To-Do List !"

    ACTIONS = (
        "1. Add task",
        "2. View tasks",
        "3. Mark task as complete",
        "4. Delete task",
        "5. Exit",
    )

    def __init__(self, root):
        import tkinter as tk
        from tkinter import messagebox, ttk

        self.root = root
        self.tk = tk
        self.messagebox = messagebox
        self.tasks = []

        root.title("To-Do List")
        root.geometry("520x440")
        root.minsize(400, 320)

        frame = ttk.Frame(root, padding=16)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="To-Do List", font=("TkDefaultFont", 16, "bold")).pack(
            anchor=tk.W, pady=(0, 12)
        )

        ttk.Label(frame, text="Choose an action:").pack(
            anchor=tk.W, pady=(0, 2)
        )
        action_frame = ttk.Frame(frame)
        action_frame.pack(fill=tk.X)
        for index, action in enumerate(self.ACTIONS, start=1):
            row, column = divmod(index - 1, 2)
            ttk.Button(
                action_frame,
                text=action,
                command=lambda choice=index: self.run_action(choice),
            ).grid(row=row, column=column, sticky=tk.EW, padx=2, pady=2)
        action_frame.columnconfigure(0, weight=1)
        action_frame.columnconfigure(1, weight=1)

        entry_frame = ttk.Frame(frame)
        entry_frame.pack(fill=tk.X, pady=(8, 10))

        ttk.Label(entry_frame, text="Task title:").pack(side=tk.LEFT, padx=(0, 8))
        self.entry = ttk.Entry(entry_frame)
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.entry.bind("<Return>", lambda event: self.run_action(1))
        entry_frame.grid(row=1, column=0, sticky=tk.EW, pady=(0, 10))
        entry_frame.columnconfigure(0, weight=1)
        entry_frame.pack(fill=tk.X, pady=(0, 10))

        self.entry = ttk.Entry(entry_frame)
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.entry.bind("<Return>", lambda event: self.add_task())
        ttk.Button(entry_frame, text="Add task", command=self.add_task).pack(
            side=tk.LEFT, padx=(8, 0)
        )

        list_frame = ttk.Frame(frame)
        list_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.task_list = tk.Listbox(list_frame, selectmode=tk.SINGLE)
        self.task_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.task_list.configure(yscrollcommand=scrollbar.set)
        scrollbar.configure(command=self.task_list.yview)

        self.status_label = ttk.Label(frame, anchor=tk.W)
        self.status_label.pack(fill=tk.X, pady=(8, 0))
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        ttk.Button(
            button_frame,
            text="Mark complete",
            command=self.complete_selected_task,
        ).pack(side=tk.LEFT)
        ttk.Button(
            button_frame,
            text="Delete",
            command=self.delete_selected_task,
        ).pack(side=tk.LEFT, padx=(8, 0))

        self.status_label = tk.Label(
            frame,
            anchor=tk.W,
            fg="red",
            font=("TkDefaultFont", 10, "bold")
        )
        self.status_label.pack(fill=tk.X, pady=(8, 0))

        self.refresh_tasks()
        self.entry.focus_set()

    def refresh_tasks(self):
        self.tasks = Todo.load_tasks()
        self.task_list.delete(0, self.tk.END)

        for task in self.tasks:
            status = "x" if task["completed"] else " "
            self.task_list.insert(
                self.tk.END, f"{task['id']}. [{status}] {task['title']}"
            )

        self.status_label.config(text=f"{len(self.tasks)} Total tasks")

    def show_welcome_message(self):
        self.status_label.config(
            text=f"{self.WELCOME_MESSAGE} ({len(self.tasks)} task(s))"
        )

    def run_action(self, choice):
        if choice == 1:
            self.add_task()
        elif choice == 2:
            self.refresh_tasks()
        elif choice == 3:
            self.complete_selected_task()
        elif choice == 4:
            self.delete_selected_task()
        elif choice == 5:
            self.root.destroy()
        else:
            self.messagebox.showwarning(
                "Invalid choice", "Choose an action numbered 1 to 5."
            )

    def add_task(self):
        title = self.entry.get().strip()
        if not title:
            self.messagebox.showwarning("Missing title", "Enter a task title first.")
            self.entry.focus_set()
            return

        Todo.add_task(title)
        self.entry.delete(0, self.tk.END)
        self.refresh_tasks()

    def _selected_task(self):
        selection = self.task_list.curselection()
        if not selection:
            self.messagebox.showwarning(
                "No task selected", "Select a task first."
            )
            return None

        index = selection[0]
        if index >= len(self.tasks):
            return None
        return self.tasks[index]

    def complete_selected_task(self):
        task = self._selected_task()
        if task is None:
            return

        Todo.mark_complete(task["id"])
        self.refresh_tasks()

    def delete_selected_task(self):
        task = self._selected_task()
        if task is None:
            return

        confirmed = self.messagebox.askyesno(
            "Delete task", f"Delete '{task['title']}'?"
        )
        if not confirmed:
            return

        Todo.delete_task(task["id"])
        self.refresh_tasks()

    def refresh_tasks(self):
        self.tasks = Todo.load_tasks()
        self.task_list.delete(0, self.tk.END)

        for task in self.tasks:
            status = "x" if task["completed"] else " "
            self.task_list.insert(
            self.tk.END, f"{task['id']}. [{status}] {task['title']}"
            )

    # Calculer le nombre de tâches terminées
        completed_count = sum(1 for task in self.tasks if task["completed"])

    # Nombre total de tâches
        total_count = len(self.tasks)

        self.status_label.config(
            text=f"{completed_count} Completed / {total_count} Total tasks"
    )


def main():
    import tkinter as tk

    root = tk.Tk()
    TodoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
