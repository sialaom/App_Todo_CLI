import Todo
class TodoApp:
    BASE_WIDTH = 520
    BASE_HEIGHT = 440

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

        family = tkfont.nametofont("TkDefaultFont").actual("family")

        self.text_font = tkfont.Font(
            root=root, family=family, size=11
        )

        self.title_font = tkfont.Font(
            root=root, family=family, size=18, weight="bold"
        )

        self.style = ttk.Style(root)
        self.style.configure("App.TButton", font=self.text_font)
        self.style.configure("App.TLabel", font=self.text_font)

        self.scale = None

        frame = ttk.Frame(root, padding=16)
        frame.pack(fill=tk.BOTH, expand=True)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(2, weight=1)
        self.frame = frame

        ttk.Label(
            frame,
            text="To-Do List",
            font=self.title_font,
            foreground="#2563eb",
        ).grid(row=0, column=0, pady=(0, 12))
        frame = ttk.Frame(root, padding=16)
        frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(frame, text="To-Do List", font=("TkDefaultFont", 16, "bold")).pack(
            anchor=tk.W, pady=(0, 12)
        )

        entry_frame = ttk.Frame(frame)
        entry_frame.pack(fill=tk.X, pady=(0, 10))
        self.entry = ttk.Entry(
            entry_frame, font=self.text_font, width=1
        )
        self.entry.grid(row=0, column=0, sticky=tk.NSEW)
        self.entry.bind("<Return>", lambda event: self.add_task())

        ttk.Button(
            entry_frame,
            text="Add task",
            command=self.add_task,
            style="App.TButton",
        ).grid(row=0, column=1, padx=(8, 0))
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
        self.task_list = tk.Listbox(
            list_frame,
            selectmode=tk.SINGLE,
            font=self.text_font,
            width=1,
            height=1,
        )
        self.task_list = tk.Listbox(list_frame, selectmode=tk.SINGLE)
        self.task_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.task_list.configure(yscrollcommand=scrollbar.set)
        scrollbar.configure(command=self.task_list.yview)

        button_frame = ttk.Frame(frame)
        button_frame.grid(row=3, column=0, sticky=tk.EW, pady=(10, 0))
        button_frame.columnconfigure((0, 1), weight=1, uniform="actions")
        button_frame.pack(fill=tk.X, pady=(10, 0))
        ttk.Button(
            button_frame,
            text="Mark complete",
            command=self.complete_selected_task,
            style="App.TButton",
        ).grid(row=0, column=0, sticky=tk.EW)
        ).pack(side=tk.LEFT)
        ttk.Button(
            button_frame,
            text="Delete",
            command=self.delete_selected_task,
        ).pack(side=tk.LEFT, padx=(8, 0))

        self.status_label = ttk.Label(
            frame, anchor=tk.W, style="App.TLabel"
        )
        self.status_label.grid(
            row=4, column=0, sticky=tk.EW, pady=(8, 0)
        )

        root.bind("<Configure>", self._on_resize)
        self.status_label = tk.Label(
            frame,
            anchor=tk.W,
            fg="red",
            font=("TkDefaultFont", 10, "bold")
        )
        self.status_label.pack(fill=tk.X, pady=(8, 0))


        self.refresh_tasks()
        self.entry.focus_set()
    def _on_resize(self, event):
        if event.widget is not self.root:
            return

        scale = min(
            event.width / self.BASE_WIDTH,
            event.height / self.BASE_HEIGHT,
        )

        scale = round(max(0.8, min(scale, 2.0)), 2)

        if scale == self.scale:
            return

        self.scale = scale

        self.text_font.configure(size=round(11 * scale))
        self.title_font.configure(size=round(18 * scale))

        self.style.configure(
            "App.TButton",
            padding=(round(8 * scale), round(3 * scale)),
        )

        self.frame.configure(padding=round(16 * scale))

    def refresh_tasks(self):
        self.tasks = sorted(
            Todo.load_tasks(),
            key=lambda task: task["completed"],
        )

    def refresh_tasks(self):
        self.tasks = Todo.load_tasks()
        self.task_list.delete(0, self.tk.END)

        for task in self.tasks:
            status = "x" if task["completed"] else " "

            self.task_list.insert(
                self.tk.END,
                f"{task['id']}. [{status}] {task['title']}",
            )
        self.status_label.config(
            text=f"{len(self.tasks)} task(s)"
        )
        self.status_label.config(text=f"{len(self.tasks)} Total tasks"

    def add_task(self):
        title = self.entry.get().strip()

        if not title:
            self.messagebox.showwarning(
                "Missing title",
                "Enter a task title first."
            )
            self.entry.focus_set()
            return

        Todo.add_task(title)

        self.entry.delete(0, self.tk.END)
        self.refresh_tasks()

        self.messagebox.showinfo(
            "Success",
            "Tâche ajoutée avec succès !\n"
            "Vous pouvez ajouter une autre tâche."
        )

        self.entry.focus_set()

    def _selected_task(self):
        selection = self.task_list.curselection()

        if not selection:
            self.messagebox.showwarning(
                "No task selected",
                "Select a task first.",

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
            "Delete task",
            f"Delete '{task['title']}'?",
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
