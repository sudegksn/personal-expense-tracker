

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
        date = input("Enter expense date (YYYY-MM-DD): ")
        amount = float(input("Enter expense amount: "))
        category = input("Enter expense category: ")
        description = input("Enter expense description: ")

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
