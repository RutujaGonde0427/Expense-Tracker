
expenses = []

while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        date = input("Enter Date: ").strip()
        category = input("Enter Category: ").strip()
        amount_input = input("Enter Amount: ").strip()

        if not date or not category or not amount_input:
            print("Error: Fields cannot be empty.")

        else:
            try:
                amount = float(amount_input)

                if amount <= 0:
                    print("Error: Amount must be positive.")

                else:
                    note = input("Enter Note: ").strip()

                    expense = {
                        "date": date,
                        "category": category,
                        "amount": amount,
                        "note": note
                    }

                    expenses.append(expense)

                    print("Expense added successfully!")

            except ValueError:
                print("Error: Enter a valid amount.")

    elif choice == "2":

        print("\n===== ALL EXPENSES =====")

        if len(expenses) == 0:
            print("No expenses found.")

        else:
            for expense in expenses:
                print("Date:", expense["date"])
                print("Category:", expense["category"])
                print("Amount:", expense["amount"])
                print("Note:", expense["note"])
                print("-------------------")

    elif choice == "3":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")
