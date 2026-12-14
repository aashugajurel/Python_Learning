balance = 10000

while True:
    print("ATM Choices")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            print(f"Current Balance: Rs. {balance}")

        case 2:
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                balance += amount
                print("Deposit successful!")
            else:
                print("Invalid amount!")

        case 3:
            amount = float(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Invalid amount!")

            elif amount > balance:
                print("Insufficient balance!")

            else:
                balance -= amount
                print("Withdrawal successful!")

        case 4:
            print("Thank you for using our ATM!")
            break

        case _:
            print("Invalid choice!")