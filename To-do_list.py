import customtkinter as ctk
from datetime import datetime
import json
import os

ctk.set_appearance_mode("Dark")

class TodoList(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("To Do List")
        self.geometry("700x500")
        self.resizable(True, True)

        self.tasks = []
        self.load_tasks()

        self.create_widgets()
        self.update_task_list()

    def create_widgets(self):
        top_frame = ctk.CTkFrame(self, height=40)
        top_frame.pack(fill="x")
        top_frame.pack_propagate(False)
        # Заголовок
        title_label = ctk.CTkLabel(
            top_frame,
            text="Мои задачи",
            font=("Arial", 24, "bold"),
            text_color= "white"
        )
        title_label.place(relx=0.5, rely=0.5, anchor="center")

        #top_frame = ctk.CTkFrame(a)
        #top_frame.pack(fill="x", pady=10, padx=200)

        self.theme_button = ctk.CTkButton(
            top_frame,
            text="Тема: Тёмная",
            command=self.toggle_theme,
            width=100,
            height=20,
        )
        self.theme_button.pack(side="left", anchor="nw")

        # Фрейм для ввода
        input_frame = ctk.CTkFrame(self)
        input_frame.pack(fill="x", padx=20, pady=10)

        # Поле ввода
        self.task_entry = ctk.CTkEntry(
            input_frame,
            placeholder_text="Введите новую задачу...",
            font=("Arial", 16),
            height=40
        )
        self.task_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.task_entry.bind("<Return>", lambda e: self.add_task())

        # Кнопка добавления
        add_button = ctk.CTkButton(
            input_frame,
            text="Добавить",
            command=self.add_task,
            width=100,
            height=40,
            fg_color="green",
            hover_color = "dark green"
        )
        add_button.pack(side="right")

        # Фрейм для списка задач
        self.tasks_frame = ctk.CTkScrollableFrame(self)
        self.tasks_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Кнопка очистки
        clear_button = ctk.CTkButton(
            self,
            text="Очистить все задачи",
            command=self.clear_all,
            fg_color="red",
            hover_color="darkred"
        )
        clear_button.pack(pady=20)

    def add_task(self):
        task_text = self.task_entry.get().strip()
        if task_text:
            task = {
                "text": task_text,
                "completed": False,
                "date": datetime.now().strftime("%d.%m.%Y %H:%M")
            }
            self.tasks.append(task)
            self.task_entry.delete(0, "end")
            self.update_task_list()
            self.save_tasks()

    def toggle_task(self, index):
        self.tasks[index]["completed"] = not self.tasks[index]["completed"]
        self.update_task_list()
        self.save_tasks()

    def delete_task(self, index):
        self.tasks.pop(index)
        self.update_task_list()
        self.save_tasks()

    def toggle_theme(self):
        current = ctk.get_appearance_mode()
        if current == "Dark":
            ctk.set_appearance_mode("Light")
            self.theme_button.configure(text="Тема: Светлая")
        else:
            ctk.set_appearance_mode("Dark")
            self.theme_button.configure(text="Тема: Тёмная")


    def update_task_list(self):
        # Очищаем фрейм
        for widget in self.tasks_frame.winfo_children():
            widget.destroy()

        # Добавляем задачи
        for i, task in enumerate(self.tasks):
            task_frame = ctk.CTkFrame(self.tasks_frame)
            task_frame.pack(fill="x", pady=5)

            # Чекбокс
            checkbox = ctk.CTkCheckBox(
                task_frame,
                text="",
                width=20,
                command=lambda idx=i: self.toggle_task(idx)
            )
            checkbox.pack(side="left", padx=10)
            if task["completed"]:
                checkbox.select()

            # Текст задачи
            task_text = task["text"]
            if task["completed"]:
                task_text = f"✓ {task_text}"

            text_label = ctk.CTkLabel(
                task_frame,
                text=task_text,
                font=("Arial", 14),
                anchor="w"
            )
            text_label.pack(side="left", fill="x", expand=True, padx=10)

            # Дата
            date_label = ctk.CTkLabel(
                task_frame,
                text=task["date"],
                font=("Arial", 10),
                text_color="gray"
            )
            date_label.pack(side="left", padx=10)

            # Кнопка удаления
            delete_button = ctk.CTkButton(
                task_frame,
                text="✕",
                width=30,
                height=30,
                fg_color="red",
                hover_color="darkred",
                command=lambda idx=i: self.delete_task(idx)
            )
            delete_button.pack(side="right", padx=10)

    def clear_all(self):
        self.tasks.clear()
        self.update_task_list()
        self.save_tasks()

    def save_tasks(self):
        with open("tasks.json", "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=2)

    def load_tasks(self):
        if os.path.exists("tasks.json"):
            try:
                with open("tasks.json", "r", encoding="utf-8") as f:
                    self.tasks = json.load(f)
            except:
                self.tasks = []


if __name__ == "__main__":
    app = TodoList()
    app.mainloop()