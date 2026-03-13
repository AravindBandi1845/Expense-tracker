from services.tracker import ExpenseTracker
# File path for storing expenses
FILE_PATH = "data/expenses.json"
# Create tracker instance
tracker = ExpenseTracker(FILE_PATH)
while True:
    print("\n--- Personal Expense Tracker ---")
    print("1. Add Expense")
    print("2. List All Expenses")
    print("3. Total Spending")
    print("4. Expenses by Category")
    print("5. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        try:
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            date = input("Enter date (YYYY-MM-DD): ")
            tracker.add_expense(amount, category, date)
            print("Expense added successfully!")
        except ValueError as e:
            print(f"Error: {e}")

    elif choice == "2":
        expenses = tracker.get_all_expenses()
        if not expenses:
            print("No expenses yet.")
        for exp in expenses:
            print(f"{exp.date} | {exp.category} | {exp.amount}")

    elif choice == "3":
        total = tracker.get_total_amount()
        print(f"Total spending: {total}")

    elif choice == "4":
        category = input("Enter category to filter: ")
        filtered = tracker.get_expenses_by_category(category)
        if not filtered:
            print("No expenses in this category.")
        for exp in filtered:
            print(f"{exp.date} | {exp.category} | {exp.amount}")

    elif choice == "5":
        print("Exiting. Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")

