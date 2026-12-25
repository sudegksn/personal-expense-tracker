# Personal Expense Tracker - main menu
# This file shows the main menu and lets the user add expenses.
# The user enters a date, an amount, a category and a description.

from datetime import datetime  # I use this to check the dates.
from storage import load_expenses, save_expenses

# I load the saved expenses from the JSON file.
expenses = load_expenses()

while True:  # This keeps the menu running until the user exits.
    print("\n===== EXPENSE TRACKER =====")  # I print the program title.
    print("1 - Add Expense")  # Option to add a new expense.
    print("2 - List Expenses")  # Option to see all expenses.
    print("3 - Delete Expense")  # Option to delete an expense.
    print("4 - Monthly Summary")  # Option to see the monthly summary.
    print("5 - Exit")  # Option to exit the program.

    choice = input("Please enter your choice: ")  # I ask the user to choose an option.

    if choice == "1":  # If the user chooses 1, the add expense section starts.

        while True:  # I keep asking for the date until it is correct.
            date = input("Enter expense date (YYYY-MM-DD): ").strip()  # I get the date from the user.

            try:  # I use try to check if the date is valid.
                date_check = datetime.strptime(date, "%Y-%m-%d")  # I check the date format.

                if date_check.strftime("%Y-%m-%d") == date:  # I check if the date is in the correct format.
                    break  # I exit the loop if the date is correct.
                else:  # If the date format is not correct, this part runs.
                    print("Please enter the date in YYYY-MM-DD format.")

            except ValueError:  # This runs if the date is invalid.
                print("Invalid date! Please try again.")

        while True:  # I keep asking for the amount until it is valid.
            try:  # I use try to check the amount input.
                amount = float(input("Enter expense amount: "))  # I get the amount and convert it to a number.

                if amount <= 0:  # I check if the amount is zero or negative.
                    print("The amount must be greater than zero!")
                else:  # If the amount is valid, this part runs.
                    break  # I exit the loop when the amount is correct.

            except ValueError:  # This runs if the user enters something that is not a number.
                print("Please enter a valid number.")

        while True:  # I keep asking for the category until it is not empty.
            category = input("Enter expense category: ").strip()  # I get the category from the user.

            if category == "":  # I check if the category is empty.
                print("Category cannot be empty!")
            else:  # If the category is not empty, this part runs.
                break  # I exit the loop.

        description = input("Enter expense description: ").strip()  # I get the expense description.

        expense = {  # I create a dictionary to store the expense information.
            "date": date,  # I store the expense date.
            "amount": amount,  # I store the expense amount.
            "category": category,  # I store the expense category.
            "description": description  # I store the expense description.
        }

        expenses.append(expense)  # I add the new expense to the list.
        # I save the updated expense list to the JSON file.
        save_expenses(expenses)
        

        print("Expense added successfully!")  # I show a success message.

    elif choice == "2":  # If the user chooses 2, this part runs.
        print("Listing expenses is coming soon!")

    elif choice == "3":  # If the user chooses 3, this part runs.
        print("Deleting expenses is coming soon!")

    elif choice == "4":  # If the user chooses 4, this part runs.
        print("Monthly summary is coming soon!")

    elif choice == "5":  # If the user chooses 5, the program exits.
        print("Exiting the program...")
        break  # I stop the main loop.

    else:  # If the user enters an option that is not in the menu, this part runs.
        print("Invalid choice!")

   
