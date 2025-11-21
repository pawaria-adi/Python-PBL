import csv
from datetime import datetime

FILE = "expenses.csv"


# -----------------------------
# Ensure CSV File Exists
# -----------------------------
def initialize_file():
    try:
        open(FILE, "x").write("Date,Category,Amount,Description\n")
    except FileExistsError:
        pass


# -----------------------------
# Add an Expense
# -----------------------------
def add_expense():
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if date == "":
        date = datetime.now().strftime("%Y-%m-%d")

    category = input("Category: ").title()
    amount = float(input("Amount: "))
    description = input("Description: ")

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, amount, description])

    print("Expense added.\n")


# -----------------------------
# View All Expenses
# -----------------------------
def view_expenses():
    print("\n---- All Expenses ----")
    with open(FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)  # skip header
        for row in reader:
            print(f"{row[0]} | {row[1]} | ₹{row[2]} | {row[3]}")
    print()


# -----------------------------
# Search by Category
# -----------------------------
def search_by_category():
    search = input("Enter category to search: ").title()
    print(f"\n---- Expenses in {search} ----")

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)

        found = False
        for row in reader:
            if row[1] == search:
                print(f"{row[0]} | ₹{row[2]} | {row[3]}")
                found = True

    if not found:
        print("No expenses found.")
    print()


# -----------------------------
# Monthly Summary
# -----------------------------
def monthly_summary():
    month = input("Enter month (MM): ")
    year = input("Enter year (YYYY): ")

    total = 0
    with open(FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            date = row[0]
            if date.startswith(f"{year}-{month}"):
                total += float(row[2])

    print(f"\nTotal expenses for {month}/{year}: ₹{total}\n")


# -----------------------------
# Delete an Expense
# -----------------------------
def delete_expense():
    date = input("Enter date of expense to delete (YYYY-MM-DD): ")
    amount = input("Enter amount to delete: ")

    rows = []
    deleted = False

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] == date and row[2] == amount and not deleted:
                deleted = True
                continue
            rows.append(row)

    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    if deleted:
        print("Expense deleted.\n")
    else:
        print("Expense not found.\n")


# -----------------------------
# Main Menu
# -----------------------------
def menu():
    initialize_file()

    while True:
        print("====== EXPENSE TRACKER ======")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search by Category")
        print("4. Monthly Summary")
        print("5. Delete an Expense")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_by_category()
        elif choice == "4":
            monthly_summary()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")


# Run the program
menu()
