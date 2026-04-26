from deposit import deposit
from withdraw import withdraw
from balance import show_balance
from statement import show_statement

def atm():
    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Statement")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            show_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            show_statement()
        elif choice == "5":
            print("Thank you")
            break
        else:
            print("Invalid choice")

atm()