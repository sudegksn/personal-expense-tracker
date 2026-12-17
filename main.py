
from datetime import datetime

expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1 - Add Expense")
    print("2 - List Expenses")
    print("3 - Delete Expense")
    print("4 - Monthly Summary")
    print("5 - Exit")

    choice = input("Please enter your choice: ")

    if choice == "1":

        while True:
            date = input("Enter expense date (YYYY-MM-DD): ").strip()

            try:
                date_check = datetime.strptime(date, "%Y-%m-%d")

                if date_check.strftime("%Y-%m-%d") == date:
                    break
                else:
                    print("Please enter the date in YYYY-MM-DD format.")

            except ValueError:
                print("Invalid date! Please try again.")

        while True:
            try:
                amount = float(input("Enter expense amount: "))

                if amount <= 0:
                    print("The amount must be greater than zero!")
                else:
                    break

            except ValueError:
                print("Please enter a valid number.")

        while True:
            category = input("Enter expense category: ").strip()

            if category == "":
                print("Category cannot be empty!")
            else:
                break

        description = input("Enter expense description: ").strip()

        expense = {
            "date": date,
            "amount": amount,
            "category": category,
            "description": description
        }

        expenses.append(expense)

        print("Expense added successfully!")

    elif choice == "2":
        print("Listing expenses is coming soon!")

    elif choice == "3":
        print("Deleting expenses is coming soon!")

    elif choice == "4":
        print("Monthly summary is coming soon!")

    elif choice == "5":
        print("Exiting the program...")
        break

    else:
        print("Invalid choice!")
