# Expense Tracker Project

expenses = []

def show_menu():
    print("\n--- Expense Tracker Menu ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter expense amount: "))
        expenses.append((name, amount))
        print("Expense added successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            print("\nYour Expenses:")
            for i in range(len(expenses)):
                print(i + 1, ".", expenses[i][0], "-", expenses[i][1])

    elif choice == "3":
        total = 0
        for expense in expenses:
            total += expense[1]
        print("Total Expense:", total)

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")