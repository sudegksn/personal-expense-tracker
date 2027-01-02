# Personal Expense Tracker - main menu
# This file shows the main menu and lets the user add expenses.
# The user enters a date, an amount, a category and a description.

from datetime import datetime  # I use this to check the dates.
from storage import load_expenses, save_expenses
from charts import show_category_chart, show_monthly_chart
# This function shows all expenses in a numbered list.
def show_expenses(expenses):
    """Show all saved expenses."""

    # I check if the expense list is empty.
    if not expenses:
        print("No expenses found.")
        return

    # I print the table headings.
    print("\nNo.  Date          Amount  Category        Description")
    print("-" * 75)

    # I show each expense with a number starting from 1.
    for number, expense in enumerate(expenses, start=1):
        print(
            f"{number:<4}"
            f"{expense['date']:<14}"
            f"{expense['amount']:>8.2f}  "
            f"{expense['category']:<15}"
            f"{expense['description']}"
        )


# This function filters expenses by category.
def filter_by_category(expenses, category):
    """Return expenses that match the selected category."""

    # I create a new list with matching categories.
    return [
        expense for expense in expenses
        if expense["category"].strip().lower() == category.strip().lower()
    ]


# This function filters expenses by month.
def filter_by_month(expenses, month):
    """Return expenses that match the selected month."""

    # I compare the first seven characters of each expense date with the month.
    return [
        expense for expense in expenses
        if expense["date"][:7] == month
    ]

# This function calculates the total amount for each category.
def get_category_totals(expenses):
    """Return the total amount for each category."""

    # I create an empty dictionary to store category totals.
    totals = {}

    # I calculate the total amount for each category.
    for expense in expenses:
        category = expense["category"].strip().capitalize()
        amount = expense["amount"]

        totals[category] = totals.get(category, 0) + amount

    # I return the category totals.
    return totals

# This function shows the monthly expense summary.
def show_summary(expenses, month):
    """Show the total expenses and category details for a month."""

    # I get the expenses for the selected month.
    monthly_expenses = filter_by_month(expenses, month)

    # I check if there are no expenses for this month.
    if not monthly_expenses:
        print("No expenses found for this month.")
        return

    # I calculate the total amount and number of expenses.
    total = sum(expense["amount"] for expense in monthly_expenses)
    expense_count = len(monthly_expenses)

    print(f"\n===== SUMMARY FOR {month} =====")
    print(f"Total: {total:.2f}")
    print(f"Number of expenses: {expense_count}")

    # I get the total amount for each category.
    totals = get_category_totals(monthly_expenses)

    print("\nBy category:")

    # I calculate and show the percentage of each category.
    for category, category_total in totals.items():
        percentage = (category_total / total) * 100
        print(f"{category:<18}{category_total:>8.2f}   {percentage:>5.1f}%")

    # I find the expense with the highest amount.
    highest_expense = monthly_expenses[0]
    for expense in monthly_expenses:
        if expense["amount"] > highest_expense["amount"]:
            highest_expense = expense
    print(
        f"\nHighest expense: {highest_expense['amount']:.2f} - "
        f"{highest_expense['category']} ({highest_expense['description']})"
    )


# This function calculates the total amount for each month.
def get_monthly_totals(expenses):
    """Return the total amount of expenses for each month."""

    # I create an empty dictionary to store monthly totals.
    totals = {}

    # I calculate the total amount for each month.
    for expense in expenses:
        month = expense["date"][:7]
        amount = expense["amount"]

        totals[month] = totals.get(month, 0) + amount

    # I return the monthly totals.
    return totals




# I load the saved expenses from the JSON file.
expenses = load_expenses()

while True:  # This keeps the menu running until the user exits.
    print("\n===== EXPENSE TRACKER =====")  # I print the program title.
    print("1 - Add Expense")
    print("2 - List Expenses")
    print("3 - Delete Expense")
    print("4 - Monthly Summary")
    print("5 - Filter Expenses")
    print("6 - Show Charts")
    print("7 - Exit")
  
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

    
    elif choice == "2":
        # I show all saved expenses.
        show_expenses(expenses)


    
    elif choice == "3":
        # I check if there are any expenses to delete.
        if not expenses:
            print("There are no expenses to delete.")
        else:
            # I show the expenses before deleting one.
            show_expenses(expenses)

            try:
                # I ask the user which expense they want to delete.
                expense_number = int(input("Enter the expense number to delete: "))

                # I check if the entered number is valid.
                if 1 <= expense_number <= len(expenses):

                    # I delete the selected expense from the list.
                    expenses.pop(expense_number - 1)

                    # I save the updated list to the JSON file.
                    save_expenses(expenses)

                    print("Expense deleted successfully.")

                else:
                    # I show an error message for an invalid number.
                    print("Invalid number.")

            except ValueError:
                # I show an error message if the user does not enter a number.
                print("Please enter a number.")


     
    elif choice == "4":
        # I ask the user to enter a month.
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            # I check if the month has the correct format.
            month_check = datetime.strptime(month, "%Y-%m")

            if month_check.strftime("%Y-%m") == month:
                # I show the summary for the selected month.
                show_summary(expenses, month)
            else:
                print("Invalid month format. Please use YYYY-MM.")

        except ValueError:
            # I show an error if the month format is incorrect.
            print("Invalid month format. Please use YYYY-MM.")

        


    
    elif choice == "5":
        # I ask the user how they want to filter expenses.
        print("1 - By category")
        print("2 - By month")

        filter_choice = input("Please enter your choice: ").strip()

        if filter_choice == "1":
            # I ask for a category and filter the expenses.
            category = input("Enter category: ").strip()
            filtered_expenses = filter_by_category(expenses, category)

            # I show the filtered expenses.
            show_expenses(filtered_expenses)

        elif filter_choice == "2":
            # I ask for a month in YYYY-MM format.
            month = input("Enter month (YYYY-MM): ").strip()

            try:
                # I check if the month has the correct format.
                month_check = datetime.strptime(month, "%Y-%m")

                if month_check.strftime("%Y-%m") == month:
                    # I filter expenses by the selected month.
                    filtered_expenses = filter_by_month(expenses, month)

                    # I show the filtered expenses.
                    show_expenses(filtered_expenses)
                else:
                    print("Invalid month format.")

            except ValueError:
                # I show an error if the month format is incorrect.
                print("Invalid month format. Please use YYYY-MM.")

        else:
            # I show an error for an invalid filter choice.
            print("Invalid choice!")
    
    elif choice == "6":
        # I check if there are any expenses to show in charts.
        if not expenses:
            print("No expenses available for charts.")

        else:
            # I show the chart menu.
            print("1 - Category chart")
            print("2 - Monthly chart")

            chart_choice = input("Please enter your choice: ").strip()

            if chart_choice == "1":
                # I ask the user to enter a month.
                month = input("Enter month (YYYY-MM): ").strip()

                try:
                    # I check if the month format is correct.
                    month_check = datetime.strptime(month, "%Y-%m")

                    if month_check.strftime("%Y-%m") == month:
                        # I get expenses for the selected month.
                        monthly_expenses = filter_by_month(expenses, month)

                        if not monthly_expenses:
                            print("No expenses found for this month.")
                        else:
                            # I calculate category totals for the selected month.
                            category_totals = get_category_totals(monthly_expenses)

                            # I show the category pie chart.
                            show_category_chart(category_totals, month)

                    else:
                        print("Invalid month format. Please use YYYY-MM.")

                except ValueError:
                    # I show an error for an invalid month.
                    print("Invalid month format. Please use YYYY-MM.")

            elif chart_choice == "2":
                # I calculate the total expenses for each month.
                monthly_totals = get_monthly_totals(expenses)

                # I show the monthly bar chart.
                show_monthly_chart(monthly_totals)

            else:
                # I show an error for an invalid chart choice.
                print("Invalid choice!")



    elif choice == "7":
        # I close the program.
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")

   
