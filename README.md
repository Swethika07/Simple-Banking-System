class BankAccount:

    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.balance = balance
        self.transactions = []

        if balance > 0:
            self.transactions.append(
                f"Initial deposit: ₹{balance:.2f}"
            )

    def deposit(self, amount):

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        self.balance += amount

        self.transactions.append(
            f"Deposited: ₹{amount:.2f}"
        )

        print(f"₹{amount:.2f} deposited successfully.")
        print(f"Current balance: ₹{self.balance:.2f}")

    def withdraw(self, amount):

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        if amount > self.balance:
            print("Insufficient balance!")
            return

        self.balance -= amount

        self.transactions.append(
            f"Withdrawn: ₹{amount:.2f}"
        )

        print(f"₹{amount:.2f} withdrawn successfully.")
        print(f"Current balance: ₹{self.balance:.2f}")

    def check_balance(self):

        print(f"\nCurrent balance: ₹{self.balance:.2f}")

    def display_details(self):

        print("\n========== ACCOUNT DETAILS ==========")
        print(f"Account Holder : {self.name}")
        print(f"Account Number : {self.account_number}")
        print(f"Balance        : ₹{self.balance:.2f}")

    def transaction_history(self):

        print("\n========== TRANSACTION HISTORY ==========")

        if len(self.transactions) == 0:
            print("No transactions yet.")

        else:
            for i, transaction in enumerate(
                self.transactions, start=1
            ):
                print(f"{i}. {transaction}")


# Create account

print("======================================")
print("        SIMPLE BANKING SYSTEM")
print("======================================")

name = input("Enter account holder name: ")
account_number = input("Enter account number: ")

initial_deposit = float(
    input("Enter initial deposit: ₹")
)

if initial_deposit < 0:
    print("Initial deposit cannot be negative.")

else:

    account = BankAccount(
        name,
        account_number,
        initial_deposit
    )

    print("\nAccount created successfully!")

    # Main menu

    while True:

        print("\n======================================")
        print("             BANK MENU")
        print("======================================")

        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. Account Details")
        print("5. Transaction History")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            amount = float(
                input("Enter amount to deposit: ₹")
            )

            account.deposit(amount)

        elif choice == "2":

            amount = float(
                input("Enter amount to withdraw: ₹")
            )

            account.withdraw(amount)

        elif choice == "3":

            account.check_balance()

        elif choice == "4":

            account.display_details()

        elif choice == "5":

            account.transaction_history()

        elif choice == "6":

            print("\nThank you for using the")
            print("Simple Banking System!")

            break

        else:

            print("\nInvalid choice.")
            print("Please enter a number from 1 to 6.")