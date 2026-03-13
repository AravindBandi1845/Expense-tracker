from models.expense import Expense
from utils.file_handler import load_expenses, save_expenses
class ExpenseTracker:
    def __init__(self, file_path):
        self.file_path = file_path
        self.expenses = []

        raw_data = load_expenses(self.file_path)
        for item in raw_data:
            try:
                expense = Expense(
                    amount=item["amount"],
                    category=item["category"],
                    date=item["date"]
                )
                self.expenses.append(expense)
            except Exception:
                pass  # skip invalid records

    def add_expense(self, amount, category, date):
        expense = Expense(amount, category, date)
        self.expenses.append(expense)
        self.save()

    def save(self):
        data = [expense.to_dict() for expense in self.expenses]
        save_expenses(self.file_path, data)

    def get_all_expenses(self):
        return self.expenses

    def get_total_amount(self):
        total_amount = sum(expense.amount for expense in self.expenses)
        return total_amount

    def get_expenses_by_category(self, category):
        return [e for e in self.expenses if e.category == category]
