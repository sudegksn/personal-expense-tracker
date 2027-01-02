
# WARNING: Running this file overwrites all existing expenses in expenses.json.
# This file creates sample expenses for testing and demonstration.

from storage import save_expenses


# I create sample expenses from three different months.
expenses = [
    {
        "date": "2026-10-05",
        "amount": 120.0,
        "category": "Food",
        "description": "Groceries"
    },
    {
        "date": "2026-10-12",
        "amount": 45.0,
        "category": "Transport",
        "description": "Bus card"
    },
    {
        "date": "2026-10-20",
        "amount": 200.0,
        "category": "Bills",
        "description": "Electricity"
    },
    {
        "date": "2026-11-03",
        "amount": 80.0,
        "category": "Food",
        "description": "Market"
    },
    {
        "date": "2026-11-10",
        "amount": 35.0,
        "category": "Transport",
        "description": "Taxi"
    },
    {
        "date": "2026-11-15",
        "amount": 999.0,
        "category": "Food",
        "description": "Dinner"
    },
    {
        "date": "2026-12-05",
        "amount": 100.0,
        "category": "Food",
        "description": "Market"
    },
    {
        "date": "2026-12-10",
        "amount": 50.0,
        "category": "food",
        "description": "Lunch"
    },
    {
        "date": "2026-12-12",
        "amount": 30.0,
        "category": "Transport",
        "description": "Bus"
    },
    {
        "date": "2026-12-20",
        "amount": 320.0,
        "category": "Bills",
        "description": "Electricity"
    },
    {
        "date": "2026-12-25",
        "amount": 75.0,
        "category": "Shopping",
        "description": "Clothes"
    }
]


# I save the sample expenses to the JSON file.
save_expenses(expenses)

# I print a message when the sample data is saved.
print("Sample expenses created successfully!")
