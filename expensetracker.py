expenses = []

while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spending")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Expense Name: ")
        amount = float(input("Amount: "))
        expenses.append([name, amount])
        print("Expense Added!")

    elif choice == "2":
        print("\nExpenses:")
        for expense in expenses:
            print(expense[0], "-", expense[1])

    elif choice == "3":
        total = 0
        for expense in expenses:
            total = total + expense[1]
        print("Total Spending:", total)

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")