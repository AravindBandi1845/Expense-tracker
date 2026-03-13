import datetime

def validate_amount(amount):
    if not isinstance(amount, (int, float)):
        raise ValueError("Amount must be a number")
    if amount <= 0:
        raise ValueError("Amount must be greater than 0")

def validate_category(category):
    if not isinstance(category, str) or category.strip() == "":
        raise ValueError("Category must be a non-empty string")

def validate_date(date_str):
    try:
        datetime.datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format")
