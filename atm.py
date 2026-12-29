
balance = 5000
correct_pin = "1234"

def check_balance():
    print("Balance:", balance)

def deposit():
    global balance
    amount = float(input("Enter amount: "))
    if amount > 0:
        balance += amount
        print("Deposit successful!")
    else:
        print("Invalid amount")

def withdraw():
    global balance
    amount = float(input("Enter amount: "))

    if amount > 0 and amount <= balance:
        balance -= amount
        print("Withdrawal successful!")
    else:
        print("Invalid amount or insufficient balance")

def atm_menu():
    while True:
        print("\n1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice")

pin = input("Enter ATM PIN: ")

if pin == correct_pin:
    print("Login Successful!")
    atm_menu()
else:
    print("Incorrect PIN!")
