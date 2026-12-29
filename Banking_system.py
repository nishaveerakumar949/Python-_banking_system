balance = 1000

while True:
    print("\n--- BANKING SYSTEM ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        print("Your balance is:", balance)
    elif choice == "2":
        amount = int(input("Enter deposit amount: "))
        balance = balance + amount
        print("Deposited successfully. New balance:", balance)
    elif choice == "3":
        amount = int(input("Enter withdraw amount: "))
        if amount <= balance:
            balance = balance - amount
            print("Withdrawn successfully. New balance:", balance)
        else:
            print("Insufficient balance")
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice")
