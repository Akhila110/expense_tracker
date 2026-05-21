print("Program Started")

expenses = []

while True:
    print("\n=== EXPENSE TRACKER ===")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Show Balance")
    print("5. Exit")

    choice = input("Enter choice: ").strip()

    # ➤ ADD INCOME
    if choice == "1":
        amount = float(input("Enter income amount: "))
        expenses.append(("income", amount))
        print("✔ Income added!")

    # ➤ ADD EXPENSE
    elif choice == "2":
        amount = float(input("Enter expense amount: "))
        expenses.append(("expense", amount))
        print("✔ Expense added!")

    # ➤ VIEW TRANSACTIONS
    elif choice == "3":
        if len(expenses) == 0:
            print("No transactions found!")
        else:
            print("\nTransactions:")
            for i, e in enumerate(expenses, 1):
                print(f"{i}. {e[0]} - {e[1]}")

    # ➤ SHOW BALANCE
    elif choice == "4":
        income = 0
        expense = 0

        for t, a in expenses:
            if t == "income":
                income += a
            else:
                expense += a

        print("\n--- SUMMARY ---")
        print("Total Income:", income)
        print("Total Expense:", expense)
        print("Balance:", income - expense)

    # ➤ EXIT
    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Enter 1-5 only")