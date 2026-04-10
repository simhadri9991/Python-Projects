#Project - Automated Expense Tracker :-


import csv
import os

FILE_NAME = "expenses.csv"

def add_expense():
    """Simple append to CSV."""
    category = input("Enter Category: ")
    try:
        amount = input("Enter Amount: ")
        float(amount) # Just to check if it's a valid number
    except ValueError:
        print("Invalid amount!")
        return
    description = input("Enter Description: ")

    # 'a' means append - it adds to the end of the file
    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([category, amount, description])
    print("Saved!")

def view_expenses():
    """Show everything in the file."""
    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    print("\n--- Current Expenses ---")
    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            # row[0] is Category, row[1] is Amount, row[2] is Description
            print(f"Category: {row[0]} | Amount: ${row[1]} | Note: {row[2]}")

def delete_by_category():
    """Removes all rows that match a specific category."""
    target = input("Enter the Category name to delete (e.g., Food): ")
    remaining_rows = []
    found = False

    if not os.path.exists(FILE_NAME):
        return

    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0].lower() == target.lower():
                found = True
                continue # Skip this row to delete it
            remaining_rows.append(row)

    if found:
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(remaining_rows)
        print(f"Deleted all entries for '{target}'")
    else:
        print("No matching category found.")

def main():
    while True:
        print(" \n 1. Add Expense \n 2. View Expenses \n 3. Delete Expense \n 4. Exit")
        choice = input("Choice: ")
        if choice == '1': add_expense()
        elif choice == '2': view_expenses()
        elif choice == '3': delete_by_category()
        elif choice == '4': break

if __name__ == "__main__":
    main()
