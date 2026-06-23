balance = 10000
pin = "1234"
history = []

entered_pin = input("Enter ATM PIN: ")

if entered_pin == pin:

    while True:

        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transaction History")
        print("5. Change PIN")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print(f"Current Balance: ₹{balance}")

        elif choice == "2":
            amount = float(input("Enter deposit amount: ₹"))

            if amount > 0:
                balance += amount
                history.append(f"Deposited ₹{amount}")
                print("Amount deposited successfully.")
            else:
                print("Invalid amount.")

        elif choice == "3":
            amount = float(input("Enter withdrawal amount: ₹"))

            if amount <= balance:
                balance -= amount
                history.append(f"Withdrawn ₹{amount}")
                print("Please collect your cash.")
            else:
                print("Insufficient balance.")

        elif choice == "4":
            print("\nTransaction History")

            if len(history) == 0:
                print("No transactions found.")
            else:
                for transaction in history:
                    print(transaction)

        elif choice == "5":
            old_pin = input("Enter current PIN: ")

            if old_pin == pin:
                new_pin = input("Enter new PIN: ")
                pin = new_pin
                print("PIN changed successfully.")
            else:
                print("Incorrect PIN.")

        elif choice == "6":
            print("Thank you for using ATM.")
            break

        else:
            print("Invalid choice.")

else:
    print("Incorrect PIN. Access Denied.")
