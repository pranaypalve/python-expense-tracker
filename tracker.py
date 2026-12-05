import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

# 1. Create the CSV file with headers if it doesn't exist yet
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Description", "Amount"])

# 2. Add a new expense
def add_expense():
    category = input("Enter category (Food, Travel, Bills, Other): ").strip().capitalize()
    description = input("Enter short description: ").strip()
    
    try:
        amount = float(input("Enter amount (INR): "))
    except ValueError:
        print("Invalid amount! Please enter a valid number.\n")
        return

    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print("Expense saved successfully!\n")

# 3. View all saved expenses
def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.\n")
        return

    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if len(rows) <= 1:
        print("No expenses found.\n")
        return

    print("\n--- All Expenses ---")
    for row in rows[1:]:  # Skip header row
        print(f"Date: {row[0]} | Category: {row[1]} | Item: {row[2]} | Amount: Rs. {row[3]}")
    print("--------------------\n")

# 4. Calculate total and category-wise spending
def show_summary():
    total = 0.0
    category_totals = {}

    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            amt = float(row["Amount"])
            cat = row["Category"]
            total += amt
            category_totals[cat] = category_totals.get(cat, 0.0) + amt

    print("\n--- Spending Summary ---")
    print(f"Total Spent: Rs. {total:.2f}")
    for cat, amt in category_totals.items():
        print(f"  - {cat}: Rs. {amt:.2f}")
    print("------------------------\n")

# Main menu loop
def main():
    initialize_file()
    while True:
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Spending Summary")
        print("4. Exit")
        
        choice = input("Choose an option (1-4): ").strip()
        
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()