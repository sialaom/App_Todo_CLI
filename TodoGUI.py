import Todo

# Colors for the two themes
THEMES = {
    "light": {
        "bg": "#EEF1F8", "card": "#FFFFFF", "text": "#18213A", "muted": "#59627A",
        "border": "#C9D0E3", "accent": "#3D4ED8", "hover": "#2E3BB0",
        "on_accent": "#FFFFFF", "done": "#1D7A52", "danger": "#B42344",
    },
    "dark": {
        "bg": "#141A2E", "card": "#1F2842", "text": "#EEF1FB", "muted": "#A7B0CB",
        "border": "#3A466B", "accent": "#8C9BFF", "hover": "#AAB5FF",
        "on_accent": "#10152A", "done": "#62D6A0", "danger": "#FF8FA6",
    },
}

LANGUAGES = {
    "en": {
        "name": "English", "title": "To-Do List", "add": "Add task",
        "search": "Search", "all": "All", "active": "Active",
        "completed": "Completed", "complete": "Mark complete",
        "delete": "Delete", "dark": "Dark mode", "light": "Light mode",
        "count": "{total} task(s), {done} completed",
        "missing_title": "Missing title", "missing": "Enter a task title first.",
        "none_title": "No task selected", "none": "Select a task first.",
        "delete_title": "Delete task", "confirm": "Delete '{title}'?",
    },
    "fr": {
        "name": "Français", "title": "Liste de tâches", "add": "Ajouter",
        "search": "Rechercher", "all": "Toutes", "active": "À faire",
        "completed": "Terminées", "complete": "Terminer",
        "delete": "Supprimer", "dark": "Mode sombre", "light": "Mode clair",
        "count": "{total} tâche(s), {done} terminée(s)",
        "missing_title": "Titre manquant", "missing": "Saisissez d'abord un titre.",
        "none_title": "Aucune sélection", "none": "Sélectionnez d'abord une tâche.",
        "delete_title": "Supprimer la tâche", "confirm": "Supprimer « {title} » ?",
    },
    "ar": {
        "name": "العربية", "title": "قائمة المهام", "add": "إضافة",
        "search": "بحث", "all": "الكل", "active": "الجارية",
        "completed": "المنجزة", "complete": "إنجاز",
        "delete": "حذف", "dark": "الوضع الداكن", "light": "الوضع الفاتح",
        "count": "المهام: {total}، المنجزة: {done}",
        "missing_title": "العنوان مفقود", "missing": "أدخل عنوان المهمة أولاً.",
        "none_title": "لم يتم الاختيار", "none": "اختر مهمة أولاً.",
        "delete_title": "حذف المهمة", "confirm": "هل تريد حذف «{title}»؟",
    },
}

FONT = "Segoe UI"


class TodoApp:
    language = "en"
    theme = "light"

    def __init__(self, root):
        import tkinter as tk
        from tkinter import messagebox

        self.root = root
        self.tk = tk
        self.messagebox = messagebox
        self.tasks = []
        self.language = "en"
        self.theme = "light"
        self.filter = "all"
        self.search_var = tk.StringVar(master=root)

        root.title("To-Do List")
        root.geometry("760x680")
        root.minsize(640, 540)

        self.frame = None
        self.build_ui()
        self.search_var.trace_add("write", lambda *args: self.refresh_tasks())

    def t(self, key):
        return LANGUAGES[self.language][key]

    def _button(self, parent, text, command, primary=False, color=None):
        colors = THEMES[self.theme]
        bg = colors["accent"] if primary else colors["card"]
        fg = colors["on_accent"] if primary else (color or colors["text"])
        hover = colors["hover"] if primary else colors["border"]
        button = self.tk.Button(
            parent, text=text, command=command, font=(FONT, 12, "bold"),
            bg=bg, fg=fg, activebackground=hover, activeforeground=fg,
            relief="flat", bd=0, padx=16, pady=8, cursor="hand2",
            highlightthickness=1, highlightbackground=colors["border"],
        )
        button.bind("<Enter>", lambda event: button.config(bg=hover))
        button.bind("<Leave>", lambda event: button.config(bg=bg))
        return button

    def _entry(self, parent, **options):
        colors = THEMES[self.theme]
        return self.tk.Entry(
            parent, font=(FONT, 15), bg=colors["card"], fg=colors["text"],
            insertbackground=colors["text"], relief="flat",
            justify="right" if self.language == "ar" else "left",
            highlightthickness=2, highlightbackground=colors["border"],
            highlightcolor=colors["accent"], **options,
        )

    def build_ui(self, draft=""):
        """Draw the window. Called again when the language or theme changes."""
        tk = self.tk
        colors = THEMES[self.theme]
        rtl = self.language == "ar"
        start, end = ("right", "left") if rtl else ("left", "right")
        anchor = "e" if rtl else "w"

        if self.frame is not None:
            self.frame.destroy()

        self.root.title(self.t("title"))
        self.root.configure(bg=colors["bg"])
        self.frame = tk.Frame(self.root, bg=colors["bg"], padx=28, pady=22)
        self.frame.pack(fill="both", expand=True)

        def row(pady=(0, 14)):
            line = tk.Frame(self.frame, bg=colors["bg"])
            line.pack(fill="x", pady=pady)
            return line

        # Language and theme buttons
        top = row()
        for code, words in LANGUAGES.items():
            self._button(
                top, words["name"], lambda c=code: self.set_language(c),
                primary=code == self.language,
            ).pack(side=start, padx=3)
        other = "dark" if self.theme == "light" else "light"
        self._button(top, self.t(other), self.toggle_theme).pack(side=end)

        tk.Label(
            self.frame, text=self.t("title"), font=(FONT, 28, "bold"),
            bg=colors["bg"], fg=colors["text"], anchor=anchor,
        ).pack(fill="x", pady=(0, 12))

        # New task
        add_row = row()
        self._button(add_row, self.t("add"), self.add_task, primary=True).pack(
            side=end
        )
        self.entry = self._entry(add_row)
        self.entry.pack(side=start, fill="x", expand=True, ipady=8, padx=4)
        self.entry.insert(0, draft)
        self.entry.bind("<Return>", lambda event: self.add_task())

        # Search and filters
        tools = row()
        tk.Label(
            tools, text=self.t("search"), font=(FONT, 12),
            bg=colors["bg"], fg=colors["muted"],
        ).pack(side=start)
        for name in ("all", "active", "completed"):
            self._button(
                tools, self.t(name), lambda n=name: self.set_filter(n),
                primary=name == self.filter,
            ).pack(side=end, padx=2)
        self._entry(tools, textvariable=self.search_var, width=12).pack(
            side=start, fill="x", expand=True, padx=8, ipady=3
        )

        # Bottom widgets are packed first so they stay visible on resize
        self.status_label = tk.Label(
            self.frame, font=(FONT, 12), bg=colors["bg"],
            fg=colors["muted"], anchor=anchor,
        )
        self.status_label.pack(side="bottom", fill="x", pady=(10, 0))

        actions = tk.Frame(self.frame, bg=colors["bg"])
        actions.pack(side="bottom", fill="x", pady=(14, 0))
        self._button(
            actions, self.t("complete"), self.complete_selected_task, primary=True
        ).pack(side=start)
        self._button(
            actions, self.t("delete"), self.delete_selected_task,
            color=colors["danger"],
        ).pack(side=start, padx=8)

        # Task list
        list_frame = tk.Frame(
            self.frame, bg=colors["card"], padx=10, pady=10,
            highlightthickness=1, highlightbackground=colors["border"],
        )
        list_frame.pack(fill="both", expand=True)
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=end, fill="y")
        self.task_list = tk.Listbox(
            list_frame, selectmode=tk.SINGLE, font=(FONT, 16),
            bg=colors["card"], fg=colors["text"], relief="flat", bd=0,
            highlightthickness=0, activestyle="none",
            selectbackground=colors["accent"],
            selectforeground=colors["on_accent"],
            justify="right" if rtl else "left",
            yscrollcommand=scrollbar.set,
        )
        self.task_list.pack(side=start, fill="both", expand=True)
        self.task_list.bind("<Delete>", lambda event: self.delete_selected_task())
        scrollbar.configure(command=self.task_list.yview)

        self.refresh_tasks()
        self.entry.focus_set()

    def set_language(self, code):
        self.language = code
        self.build_ui(self.entry.get())

    def toggle_theme(self):
        self.theme = "dark" if self.theme == "light" else "light"
        self.build_ui(self.entry.get())

    def set_filter(self, name):
        self.filter = name
        self.build_ui(self.entry.get())

    def refresh_tasks(self):
        colors = THEMES[self.theme]
        everything = sorted(Todo.load_tasks(), key=lambda task: task["completed"])
        query = self.search_var.get().strip().casefold()

        # self.tasks holds only the visible tasks, so selection stays correct
        self.tasks = [
            task for task in everything
            if query in task["title"].casefold()
            and (self.filter == "all"
                 or task["completed"] == (self.filter == "completed"))
        ]

        self.task_list.delete(0, self.tk.END)
        for index, task in enumerate(self.tasks):
            status = "x" if task["completed"] else " "
            self.task_list.insert(
                self.tk.END, f"{task['id']}. [{status}] {task['title']}"
            )
            if task["completed"]:
                self.task_list.itemconfig(index, fg=colors["done"])

        done = sum(1 for task in everything if task["completed"])
        self.status_label.config(
            text=self.t("count").format(total=len(everything), done=done)
        )

    def add_task(self):
        title = self.entry.get().strip()
        if not title:
            self.messagebox.showwarning(self.t("missing_title"), self.t("missing"))
            self.entry.focus_set()
            return

        Todo.add_task(title)
        self.entry.delete(0, self.tk.END)
        self.refresh_tasks()

    def _selected_task(self):
        selection = self.task_list.curselection()
        if not selection:
            self.messagebox.showwarning(self.t("none_title"), self.t("none"))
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
            self.t("delete_title"), self.t("confirm").format(title=task["title"])
        )
        if not confirmed:
            return

        Todo.delete_task(task["id"])
        self.refresh_tasks()


def main():
    import tkinter as tk

    root = tk.Tk()
    TodoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()