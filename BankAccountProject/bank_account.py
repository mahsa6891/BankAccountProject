class BankAccount:
    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self._history = []
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("Account is blocked")
        if value < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return BankAccount(
            f"{self.owner} & {other.owner}",
            self.balance + other.balance
        )

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0


def main():
    print("=== Bank Account Management System ===")

    account = BankAccount("Ali", 5000)
    print("\n1. Account creation")
    print(account)
    print("Representation:", repr(account))

    print("\n2. Deposit, withdrawal, and transaction history")
    account.deposit(2000)
    account.withdraw(1000)
    print("Transaction history:", account.history)
    print("Number of transactions:", len(account))
    print("First transaction:", account[0])
    print("Second transaction:", account[1])

    print("\n3. Balance validation")
    try:
        account.balance = -500
    except ValueError as error:
        print("Validation error:", error)

    print("\n4. Second account")
    acc2 = BankAccount("Reza", 3000)
    print(acc2)

    print("\n5. Comparison operators")
    print("Are the accounts equal?", account == acc2)
    print("Is the first account balance greater?", account > acc2)

    print("\n6. Addition operator")
    acc3 = account + acc2
    print("Combined account:", acc3)
    print("Combined account representation:", repr(acc3))

    print("\n7. In-place addition")
    account += 500
    print("Balance after account += 500:", account.balance)
    print("Updated transaction history:", account.history)

    print("\n8. Read-only history check")
    copied_history = account.history
    copied_history.append("External change")
    print("Stored history is unchanged:", account.history)

    print("\n9. Closing the account")
    account.close_account()
    print("Account active:", account.is_active)
    try:
        account.deposit(100)
    except ValueError as error:
        print("Blocked account error:", error)

    print("\n10. Type conversion and Boolean evaluation")
    print("Balance as float:", float(account))
    if account:
        print("The account is active and has a positive balance.")
    else:
        print("The account is inactive or has no balance.")

    print("\n11. Additional validation tests")
    active_test_account = BankAccount("Sara", 1000)

    try:
        active_test_account.deposit(0)
    except ValueError as error:
        print("Invalid deposit:", error)

    try:
        active_test_account.withdraw(-50)
    except ValueError as error:
        print("Invalid withdrawal:", error)

    try:
        active_test_account.withdraw(5000)
    except ValueError as error:
        print("Insufficient funds:", error)

    print("Final test account balance:", active_test_account.balance)
    print("Final test account history:", active_test_account.history)


if __name__ == "__main__":
    main()