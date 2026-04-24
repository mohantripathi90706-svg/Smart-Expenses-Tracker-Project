import json

FILE_NAME = "data.json"
undo_stack = []

# ---------------- FILE HANDLING ----------------
def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# ---------------- QUICK SORT ----------------
def quick_sort(data, key):
    if len(data) <= 1:
        return data

    pivot = data[0]
    left = []
    right = []

    for item in data[1:]:
        if item[key] <= pivot[key]:
            left.append(item)
        else:
            right.append(item)

    return quick_sort(left, key) + [pivot] + quick_sort(right, key)

# ---------------- ADD ----------------
def add_expense(amount, category, date, note):
    data = load_data()

    expense = {
        "amount": amount,
        "category": category,
        "date": date,
        "note": note
    }

    data.append(expense)
    save_data(data)

    undo_stack.append(("add", expense))
    print("✅ Expense added!")

# ---------------- VIEW ----------------
def view_expenses():
    data = load_data()

    if not data:
        print("No expenses found!")
        return

    for i, exp in enumerate(data):
        print(i, exp)

# ---------------- DELETE ----------------
def delete_expense(index):
    data = load_data()

    if 0 <= index < len(data):
        removed = data.pop(index)
        save_data(data)

        undo_stack.append(("delete", removed, index))
        print("❌ Deleted!")
    else:
        print("Invalid index!")

# ---------------- EDIT ----------------
def edit_expense(index, amount, category, date, note):
    data = load_data()

    if 0 <= index < len(data):
        old = data[index]

        new_data = {
            "amount": amount,
            "category": category,
            "date": date,
            "note": note
        }

        data[index] = new_data
        save_data(data)

        undo_stack.append(("edit", old, index))
        print("✏️ Updated!")
    else:
        print("Invalid index!")

# ---------------- CATEGORY SUMMARY ----------------
def category_summary():
    data = load_data()
    summary = {}

    for exp in data:
        cat = exp["category"]
        summary[cat] = summary.get(cat, 0) + exp["amount"]

    print("📊 Category Summary:", summary)

# ---------------- MONTHLY SUMMARY ----------------
def monthly_summary(month):
    data = load_data()
    total = 0

    for exp in data:
        if month in exp["date"]:
            total += exp["amount"]

    print(f"📅 Total for {month} = {total}")

# ---------------- BUDGET ALERT ----------------
def budget_alert(limit):
    data = load_data()
    total = sum(exp["amount"] for exp in data)

    if total > limit:
        print("⚠️ Budget exceeded!")
    else:
        print("✅ Within budget")

# ---------------- SORT USING QUICK SORT ----------------
def sort_expenses(criteria):
    data = load_data()

    if not data:
        print("No expenses to sort!")
        return

    if criteria not in ["amount", "date", "category"]:
        print("Invalid criteria!")
        return

    sorted_data = quick_sort(data, criteria)

    print(f"\n🔽 Sorted by {criteria} (Quick Sort):")
    for i, exp in enumerate(sorted_data):
        print(i, exp)

# ---------------- UNDO ----------------
def undo():
    if not undo_stack:
        print("Nothing to undo!")
        return

    data = load_data()
    action = undo_stack.pop()

    if action[0] == "add":
        data.pop()

    elif action[0] == "delete":
        _, exp, index = action
        data.insert(index, exp)

    elif action[0] == "edit":
        _, old, index = action
        data[index] = old

    save_data(data)
    print("↩️ Undo successful!")

# ---------------- MENU ----------------
def main():
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Edit Expense")
        print("5. Category Summary")
        print("6. Monthly Summary")
        print("7. Budget Alert")
        print("8. Undo")
        print("9. Sort (Quick Sort)")
        print("10. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            amount = int(input("Amount: "))
            category = input("Category: ")
            date = input("Date (YYYY-MM-DD): ")
            note = input("Note: ")
            add_expense(amount, category, date, note)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            index = int(input("Index to delete: "))
            delete_expense(index)

        elif choice == "4":
            index = int(input("Index to edit: "))
            amount = int(input("New Amount: "))
            category = input("New Category: ")
            date = input("New Date: ")
            note = input("New Note: ")
            edit_expense(index, amount, category, date, note)

        elif choice == "5":
            category_summary()

        elif choice == "6":
            month = input("Enter month (YYYY-MM): ")
            monthly_summary(month)

        elif choice == "7":
            limit = int(input("Enter budget: "))
            budget_alert(limit)

        elif choice == "8":
            undo()

        elif choice == "9":
            print("Sort by: amount / date / category")
            criteria = input("Enter criteria: ").lower()
            sort_expenses(criteria)

        elif choice == "10":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")

# ---------------- RUN ----------------
main()