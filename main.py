from transaction import Transaction
from finance_manager import FinanceManager
manager = FinanceManager()  # auto-loads existing transactions

while True:
    print("\n===== Finance Manager =====")
    print("1. Show transactions")
    print("2. Add transaction")
    print("3. Delete transaction")
    print("4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        manager.show_transactions()

    elif choice == "2":
        category = input("Category: ")
        description = input("Description: ")
        amount = float(input("Amount: "))
        t = Transaction(category, description, amount)
        manager.add_transaction(t)
        print("Transaction added!")

    elif choice == "3":
        manager.show_transactions()
        index = int(input("Enter the number of the transaction to delete (starting from 0): "))
        manager.delete_transaction(index)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice, try again.")
