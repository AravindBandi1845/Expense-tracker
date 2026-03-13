from utils.validation import validate_amount, validate_category, validate_date

class Expense:
    def __init__(self, amount, category, date):
        validate_amount(amount)
        validate_category(category)
        validate_date(date)

        self.amount = amount
        self.category = category
        self.date = date
    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "date": self.date
        }