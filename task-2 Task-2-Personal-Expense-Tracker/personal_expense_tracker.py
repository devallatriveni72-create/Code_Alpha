
import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"


def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


expenses = load_expenses()


def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense():
    print("\n--- Add New Expense ---")

    title = input("Enter expense name: ").strip()
    category = input("Enter category: ").strip()

    if not title or not category:
        print("Name and category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "Title": title,
        "Category": category,
        "Amount": amount,
        "Date": date
    }

    expenses.append(expense)
    save_expenses()

    print("Expense added successfully!")


def view_expenses():
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses found.")
        return

    for i, expense in enumerate(expenses, start=1):
        print("\nExpense:", i)
        print("Name:", expense["Title"])
        print("Category:", expense["Category"])
        print("Amount: Rs.", expense["Amount"])
        print("Date:", expense["Date"])


def total_expenses():
    total = sum(expense["Amount"] for expense in expenses)

    print("\nTotal Expenses: Rs.", round(total, 2))


def category_summary():
    print("\n--- Category-wise Summary ---")

    if not expenses:
        print("No expenses found.")
        return

    summary = {}

    for expense in expenses:
        category = expense["Category"]
        summary[category] = summary.get(category, 0) + expense["Amount"]

    for category, amount in summary.items():
        print(category, ": Rs.", round(amount, 2))


def search_expense():
    keyword = input("Enter expense name to search: ").strip().lower()

    found = False

    for expense in expenses:
        if keyword in expense["Title"].lower():
            print(expense)
            found = True

    if not found:
        print("Expense not found.")


def delete_expense():
    view_expenses()

    if not expenses:
        return

    try:
        number = int(input("\nEnter expense number to delete: "))

        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            save_expenses()
            print(removed["Title"], "deleted successfully!")
        else:
            print("Invalid expense number.")

    except ValueError:
        print("Enter a valid number.")


def main():
    while True:
        print("\n================================")
        print("      PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Total Expenses")
        print("4. Category-wise Summary")
        print("5. Search Expense")
        print("6. Delete Expense")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            search_expense()
        elif choice == "6":
            delete_expense()
        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
