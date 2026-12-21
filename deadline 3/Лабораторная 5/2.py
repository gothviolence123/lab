class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Недостаточно средств!")
        elif amount > 0:
            self.balance -= amount

    def get_balance(self):
        return self.balance


if __name__ == "__main__":
    account = BankAccount("Ivanov", 100)
    account.deposit(50)
    account.withdraw(200)
    account.withdraw(30)
    print(account.get_balance())
