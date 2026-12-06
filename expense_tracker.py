
expenses = []

def add_expense():
    amount = float(input("Enter expense amount: ₹"))
    category = input("Enter expense category: ")
    expenses.append({"amount": amount, "category": category})
    print("Expense added successfully!")

def view_expenses():
    if not expenses:
        print("No expenses recorded yet.")
        return

    total = 0
    print("\n--- Your Expenses ---")
    for expense in expenses:
        print(f"{expense['category']}: ₹{expense['amount']}")
        total += expense["amount"]

    print(f"Total spending: ₹{total}")

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice. Try again.")
