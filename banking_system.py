# Simple Banking System

balance = 0
account_name = ""
account_number = ""
transactions = []


def create_account():
    global account_name, account_number, balance

    account_name = input("Enter account holder name: ")
    account_number = input("Enter account number: ")

    initial_deposit = float(input("Enter initial deposit: ₹"))

    if initial_deposit < 0:
        print("Initial deposit cannot be negative.")
        return

    balance = initial_deposit

    if initial_deposit > 0:
        transactions.append(
            f"Deposited ₹{initial_deposit:.2f}"
        )

    print("\nAccount created successfully!")
    print(f"Welcome, {account_name}!")


def deposit_money():
    global balance

    if account_name == "":
        print("\nPlease create an account first.")
        return

    amount = float(input("Enter amount to deposit: ₹"))

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    balance += amount

    transactions.append(
        f"Deposited ₹{amount:.2f}"
    )

    print(f"₹{amount:.2f} deposited successfully.")
    print(f"Current balance: ₹{balance:.2f}")


def withdraw_money():
    global balance

    if account_name == "":
        print("\nPlease create an account first.")
        return

    amount = float(input("Enter amount to withdraw: ₹"))

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    if amount > balance:
        print("Insufficient balance!")
        return

    balance -= amount

    transactions.append(
        f"Withdrawn ₹{amount:.2f}"
    )

    print(f"₹{amount:.2f} withdrawn successfully.")
    print(f"Current balance: ₹{balance:.2f}")


def check_balance():

    if account_name == "":
        print("\nPlease create an account first.")
        return

    print(f"\nCurrent balance: ₹{balance:.2f}")


def account_details():

    if account_name == "":
        print("\nPlease create an account first.")
        return

    print("\n========== ACCOUNT DETAILS ==========")
    print("Account Holder :", account_name)
    print("Account Number :", account_number)
    print(f"Balance        : ₹{balance:.2f}")


def transaction_history():

    if account_name == "":
        print("\nPlease create an account first.")
        return

    print("\n========== TRANSACTION HISTORY ==========")

    if len(transactions) == 0:
        print("No transactions yet.")
    else:
        for i, transaction in enumerate(transactions, start=1):
            print(f"{i}. {transaction}")


# Main program

while True:

    print("\n======================================")
    print("        SIMPLE BANKING SYSTEM")
    print("======================================")

    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Account Details")
    print("6. Transaction History")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        deposit_money()

    elif choice == "3":
        withdraw_money()

    elif choice == "4":
        check_balance()

    elif choice == "5":
        account_details()

    elif choice == "6":
        transaction_history()

    elif choice == "7":
        print("\nThank you for using the Simple Banking System!")
        break

    else:
        print("\nInvalid choice. Please try again.")
