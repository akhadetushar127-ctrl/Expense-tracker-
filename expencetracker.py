import sqlite3

conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    amount REAL,
    description TEXT
)
""")

conn.commit()

def add_expense():
    category = input("Category: ")
    amount = float(input("Amount: "))
    description = input("Description: ")

    cursor.execute(
        "INSERT INTO expenses (category, amount, description) VALUES (?, ?, ?)",
        (category, amount, description)
    )
    conn.commit()
    print("Expense Added Successfully!")

def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    print("\nExpenses:")
    for row in rows:
        print(row)

def delete_expense():
    expense_id = int(input("Enter Expense ID: "))
    cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    print("Expense Deleted!")

def total_expense():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    print("Total Expense:", total if total else 0)

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Total Expense")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        delete_expense()
    elif choice == "4":
        total_expense()
    elif choice == "5":
        break
    else:
        print("Invalid Choice")

conn.close()