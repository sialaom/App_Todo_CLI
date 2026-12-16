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
        from tkinter import font as tkfont
        from tkinter import messagebox, ttk

        self.root = root
        self.tk = tk
        self.messagebox = messagebox
        self.tasks = []

        root.title("To-Do List")
        root.geometry(f"{self.BASE_WIDTH}x{self.BASE_HEIGHT}")
        root.minsize(400, 320)

        # Shared fonts: changing them updates all widgets
        family = tkfont.nametofont("TkDefaultFont").actual("family")
        self.text_font = tkfont.Font(root=root, family=family, size=11)
        self.title_font = tkfont.Font(root=root, family=family, size=18, weight="bold")
        self.style = ttk.Style(root)
        self.style.configure("App.TButton", font=self.text_font)
        self.style.configure("App.TLabel", font=self.text_font)
        self.scale = None

        frame = ttk.Frame(root, padding=16)
        frame.pack(fill=tk.BOTH, expand=True)
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(2, weight=1)  # only the list absorbs extra height
        self.frame = frame

        ttk.Label(
            frame,
            text="To-Do List",
            font=self.title_font,
            foreground="#2563eb",  # blue
        ).grid(row=0, column=0, pady=(0, 12))  # centered by default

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

        self.entry = ttk.Entry(entry_frame, font=self.text_font, width=1)
        self.entry.grid(row=0, column=0, sticky=tk.NSEW)
        self.entry.bind("<Return>", lambda event: self.add_task())
        ttk.Button(
            entry_frame, text="Add task", command=self.add_task, style="App.TButton"
        ).grid(row=0, column=1, padx=(8, 0))

        list_frame = ttk.Frame(frame)
        list_frame.grid(row=2, column=0, sticky=tk.NSEW)

        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.task_list = tk.Listbox(
            list_frame, selectmode=tk.SINGLE, font=self.text_font, width=1, height=1
        )
        self.task_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.task_list.configure(yscrollcommand=scrollbar.set)
        scrollbar.configure(command=self.task_list.yview)

        self.status_label = ttk.Label(frame, anchor=tk.W)
        self.status_label.pack(fill=tk.X, pady=(8, 0))
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=3, column=0, sticky=tk.EW, pady=(10, 0))
        button_frame.columnconfigure((0, 1), weight=1, uniform="actions")
        ttk.Button(
            button_frame,
            text="Mark complete",
            command=self.complete_selected_task,
            style="App.TButton",
        ).grid(row=0, column=0, sticky=tk.EW)
        ttk.Button(
            button_frame,
            text="Delete",
            command=self.delete_selected_task,
            style="App.TButton",
        ).grid(row=0, column=1, sticky=tk.EW, padx=(8, 0))

        self.status_label = ttk.Label(frame, anchor=tk.W, style="App.TLabel")
        self.status_label.grid(row=4, column=0, sticky=tk.EW, pady=(8, 0))

        root.bind("<Configure>", self._on_resize)

        self.refresh_tasks()
        self.show_welcome_message()
        self.entry.focus_set()

    def show_welcome_message(self):
        """Display a welcome message in the status bar on startup."""
        self.status_label.config(
            text=f"{self.WELCOME_MESSAGE} ({len(self.tasks)} task(s))"
        )

    def _on_resize(self, event):
        # <Configure> is also emitted by child widgets: ignore them
        if event.widget is not self.root:
            return

        scale = min(event.width / self.BASE_WIDTH, event.height / self.BASE_HEIGHT)
        scale = round(max(0.8, min(scale, 2.0)), 2)
        if scale == self.scale:
            return
        self.scale = scale

        self.text_font.configure(size=round(11 * scale))
        self.title_font.configure(size=round(18 * scale))
        self.style.configure("App.TButton", padding=(round(8 * scale), round(3 * scale)))
        self.frame.configure(padding=round(16 * scale))

    def refresh_tasks(self):
        self.tasks = sorted(Todo.load_tasks(), key=lambda task: task["completed"])
        self.task_list.delete(0, self.tk.END)

        for task in self.tasks:
            status = "x" if task["completed"] else " "
            self.task_list.insert(
                self.tk.END, f"{task['id']}. [{status}] {task['title']}"
            )

        self.status_label.config(text=f"{len(self.tasks)} task(s)")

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
            self.messagebox.showwarning("No task selected", "Select a task first.")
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


def main():
    import tkinter as tk
    from tkinter import messagebox

    print(TodoApp.WELCOME_MESSAGE)
    root = tk.Tk()
    TodoApp(root)
    messagebox.showinfo("Bienvenue", "Bienvenue dans votre To-Do List !", parent=root)
    root.mainloop()


if __name__ == "__main__":
    main()