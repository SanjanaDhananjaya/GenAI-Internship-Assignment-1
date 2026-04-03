def run():
    balance = 10000

    while True:
        print("\n=== ATM ===")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            print("Balance:", balance)

        elif choice == "2":
            amt = float(input("Enter amount: "))
            balance += amt
            print("Deposited! New balance:", balance)

        elif choice == "3":
            amt = float(input("Enter amount: "))
            if balance - amt < 500:
                print("Minimum balance must be ₹500!")
            else:
                balance -= amt
                print("Withdrawn! New balance:", balance)

        elif choice == "4":
            break
        else:
            print("Invalid choice!")