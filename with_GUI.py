import json
import tkinter as tk
from tkinter import messagebox

FILE_NAME = "data.json"
undo_stack = []

# ---------- FILE HANDLING ----------
def load_data():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

# ---------- QUICK SORT ----------
def quick_sort(data, key):
    if len(data) <= 1:
        return data

    pivot = data[0]
    left = [x for x in data[1:] if x[key] <= pivot[key]]
    right = [x for x in data[1:] if x[key] > pivot[key]]

    return quick_sort(left, key) + [pivot] + quick_sort(right, key)

# ---------- FUNCTIONS ----------
def refresh_list(data=None):
    expense_list.delete(0, tk.END)
    if data is None:
        data = load_data()

    for i, exp in enumerate(data):
        text = f"{i} | ₹{exp['amount']} | {exp['category']} | {exp['date']} | {exp['note']}"
        expense_list.insert(tk.END, text)

def add_expense():
    try:
        data = load_data()
        exp = {
            "amount": int(amount_entry.get()),
            "category": category_entry.get(),
            "date": date_entry.get(),
            "note": note_entry.get()
        }
        data.append(exp)
        save_data(data)
        undo_stack.append(("add", exp))
        refresh_list()
        messagebox.showinfo("Success", "Expense Added")
    except:
        messagebox.showerror("Error", "Invalid Input")

def delete_expense():
    try:
        index = expense_list.curselection()[0]
        data = load_data()
        removed = data.pop(index)
        save_data(data)
        undo_stack.append(("delete", removed, index))
        refresh_list()
    except:
        messagebox.showerror("Error", "Select item")

def edit_expense():
    try:
        index = expense_list.curselection()[0]
        data = load_data()

        old = data[index]
        new = {
            "amount": int(amount_entry.get()),
            "category": category_entry.get(),
            "date": date_entry.get(),
            "note": note_entry.get()
        }

        data[index] = new
        save_data(data)
        undo_stack.append(("edit", old, index))
        refresh_list()
    except:
        messagebox.showerror("Error", "Invalid edit")

def category_summary():
    data = load_data()
    summary = {}

    for exp in data:
        summary[exp["category"]] = summary.get(exp["category"], 0) + exp["amount"]

    messagebox.showinfo("Summary", str(summary))

def budget_alert():
    try:
        limit = int(budget_entry.get())
        total = sum(exp["amount"] for exp in load_data())

        if total > limit:
            messagebox.showwarning("Alert", "Budget Exceeded!")
        else:
            messagebox.showinfo("Good", "Within Budget")
    except:
        messagebox.showerror("Error", "Invalid Budget")

def undo():
    if not undo_stack:
        messagebox.showinfo("Undo", "Nothing to undo")
        return

    data = load_data()
    action = undo_stack.pop()

    if action[0] == "add":
        data.pop()
    elif action[0] == "delete":
        _, exp, idx = action
        data.insert(idx, exp)
    elif action[0] == "edit":
        _, old, idx = action
        data[idx] = old

    save_data(data)
    refresh_list()

def sort_expenses():
    criteria = sort_var.get()
    data = load_data()

    if criteria not in ["amount", "date", "category"]:
        messagebox.showerror("Error", "Invalid sort type")
        return

    sorted_data = quick_sort(data, criteria)
    refresh_list(sorted_data)

# ---------- GUI ----------
root = tk.Tk()
root.title("Smart Expense Tracker")
root.geometry("600x600")

# Inputs
tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Date (YYYY-MM-DD)").pack()
date_entry = tk.Entry(root)
date_entry.pack()

tk.Label(root, text="Note").pack()
note_entry = tk.Entry(root)
note_entry.pack()

tk.Label(root, text="Budget").pack()
budget_entry = tk.Entry(root)
budget_entry.pack()

# Buttons
tk.Button(root, text="Add", command=add_expense).pack(pady=5)
tk.Button(root, text="Delete", command=delete_expense).pack(pady=5)
tk.Button(root, text="Edit", command=edit_expense).pack(pady=5)
tk.Button(root, text="Category Summary", command=category_summary).pack(pady=5)
tk.Button(root, text="Budget Check", command=budget_alert).pack(pady=5)
tk.Button(root, text="Undo", command=undo).pack(pady=5)

# Sorting
sort_var = tk.StringVar(value="amount")
tk.OptionMenu(root, sort_var, "amount", "date", "category").pack()
tk.Button(root, text="Sort (Quick Sort)", command=sort_expenses).pack(pady=5)

# Listbox
expense_list = tk.Listbox(root, width=80, height=15)
expense_list.pack(pady=10)

refresh_list()

root.mainloop()