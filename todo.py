import tkinter as tk
from tkinter import messagebox
import json
import os

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Todo List")
        self.root.geometry("400x500")

        # Load todos from file
        self.todos = self.load_todos()

        # Create UI elements
        self.create_widgets()

        # Update the listbox
        self.update_listbox()

    def create_widgets(self):
        # Title
        title_label = tk.Label(self.root, text="Todo List", font=("Arial", 16))
        title_label.pack(pady=10)

        # Entry frame
        entry_frame = tk.Frame(self.root)
        entry_frame.pack(pady=10)

        self.entry = tk.Entry(entry_frame, width=30)
        self.entry.pack(side=tk.LEFT, padx=5)
        self.entry.bind("<Return>", lambda event: self.add_todo())

        add_button = tk.Button(entry_frame, text="Add", command=self.add_todo)
        add_button.pack(side=tk.LEFT, padx=5)

        # Listbox frame
        listbox_frame = tk.Frame(self.root)
        listbox_frame.pack(pady=10, fill=tk.BOTH, expand=True)

        self.listbox = tk.Listbox(listbox_frame, selectmode=tk.SINGLE)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(listbox_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.listbox.yview)

        # Button frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        complete_button = tk.Button(button_frame, text="Mark Complete", command=self.mark_complete)
        complete_button.pack(side=tk.LEFT, padx=5)

        delete_button = tk.Button(button_frame, text="Delete", command=self.delete_todo)
        delete_button.pack(side=tk.LEFT, padx=5)

        # Bind double-click to mark complete
        self.listbox.bind("<Double-Button-1>", lambda event: self.mark_complete())

    def add_todo(self):
        todo_text = self.entry.get().strip()
        if todo_text:
            self.todos.append({"text": todo_text, "completed": False})
            self.save_todos()
            self.update_listbox()
            self.entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter a todo item.")

    def mark_complete(self):
        selection = self.listbox.curselection()
        if selection:
            index = selection[0]
            self.todos[index]["completed"] = not self.todos[index]["completed"]
            self.save_todos()
            self.update_listbox()
        else:
            messagebox.showwarning("Warning", "Please select a todo item to mark as complete.")

    def delete_todo(self):
        selection = self.listbox.curselection()
        if selection:
            index = selection[0]
            del self.todos[index]
            self.save_todos()
            self.update_listbox()
        else:
            messagebox.showwarning("Warning", "Please select a todo item to delete.")

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for i, todo in enumerate(self.todos):
            status = "✓" if todo["completed"] else "○"
            self.listbox.insert(tk.END, f"{status} {todo['text']}")

    def load_todos(self):
        if os.path.exists("todos.json"):
            with open("todos.json", "r") as f:
                return json.load(f)
        return []

    def save_todos(self):
        with open("todos.json", "w") as f:
            json.dump(self.todos, f)

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()