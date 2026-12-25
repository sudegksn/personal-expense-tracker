
# This file loads expenses from a JSON file and saves them.
import json

# I keep the JSON file name in a variable.
FILE_NAME = "expenses.json"


def load_expenses():
    """Load expenses from the JSON file."""
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            expenses = json.load(file)
            return expenses

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []


def save_expenses(expenses):
    """Save expenses to the JSON file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4, ensure_ascii=False)
