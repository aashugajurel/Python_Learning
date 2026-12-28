
from abc import ABC, abstractmethod


class Account(ABC):

    def __init__(self, name, account_no, balance):
        self.name = name
        self.account_no = account_no
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited:", amount)
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn:", amount)
        else:
            print("Insufficient balance or invalid amount")

    def get_balance(self):
        return self.__balance

    @abstractmethod
    def account_info(self):
        pass

    def __str__(self):
        return f"{self.name} - Account No: {self.account_no}"


class SavingsAccount(Account):

    def __init__(self, name, account_no, balance, interest):
        super().__init__(name, account_no, balance)
        self.interest = interest

    def account_info(self):
        print("Savings Account")
        print("Name:", self.name)
        print("Account No:", self.account_no)
        print("Balance:", self.get_balance())
        print("Interest Rate:", self.interest, "%")


class CurrentAccount(Account):

    def account_info(self):
        print("Current Account")
        print("Name:", self.name)
        print("Account No:", self.account_no)
        print("Balance:", self.get_balance())


account1 = SavingsAccount("Aasish", 101, 500000, 5)
account2 = CurrentAccount("Ram", 102, 10000)

print(account1)
account1.account_info()

account1.deposit(2000)
account1.withdraw(1000)

print("Updated Balance:", account1.get_balance())

account2.account_info()
