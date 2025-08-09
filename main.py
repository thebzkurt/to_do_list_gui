import tkinter as tk
from  tkinter import messagebox

root = tk.Tk()
root.title("To-Do List App")
root.geometry("600x600")
root.config(bg="#e3f2fd")

def add_task():
    task = task_entry.get()
    if task.strip():
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END )
    else:
        messagebox.showerror("Error", "Task Cannot be empty.")

def delete_task():
    selected = task_listbox.curselection()
    if selected:
        task_listbox.delete(selected[0])
    else:
        messagebox.showerror("Error", "Select a task to delete")

def clear_tasks():
    task_listbox.delete(0, tk.END)

title_label = tk.Label(root, text="To-Do List", font=("Ariel", 24), bg="#e3f2fd")
title_label.pack(pady=10)


task_entry = tk.Entry(root, font=("Ariel", 14), bg="#e3f2fd" )
task_entry.pack(pady=10)

# button frame
button_frame = tk.Frame(root, bg="#e3f2fd")
button_frame.pack(pady=10)

add_btn = tk.Button(button_frame, font=("Ariel", 12), command=add_task, bg="#4caf50", fg="black", text="Add Task")
add_btn.grid(row=0, column=0, padx=5)

delete_btn = tk.Button(button_frame, font=("Ariel", 12), command=delete_task, bg="#4caf50", fg="black", text="Delete Task")
delete_btn.grid(row=0, column=1, padx=5)

clear_btn = tk.Button(button_frame, font=("Ariel", 12), command=clear_tasks, bg="#4caf50", fg="black", text="Clear Task")
clear_btn.grid(row=0, column=2, padx=5)

# task listbox with scrollbar
frame = tk.Frame(root)
frame.pack(pady=10)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

task_listbox = tk.Listbox(frame, width=50, height=15, yscrollcommand=scrollbar.set, font=("Ariel", 12))
task_listbox.pack(pady=10)

scrollbar.config(command=task_listbox.yview)

exit_btn = tk.Button(root, text="EXIT", command=root.destroy, font=("Ariel", 12), bg="#d32f2f", fg="black")
exit_btn.pack(pady=10)

root.mainloop()