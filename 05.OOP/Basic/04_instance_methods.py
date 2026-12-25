# Instance methods are methods that operate on individual objects and take self as their first parameter.

class BankAcoount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount

    def withdraw(self,amount):
        self.balance -= amount

    def display(self):
        print("Owner:",self.owner)
        print("Balance : ",self.balance)


account = BankAcoount("Aasish",50000)

account.deposit(30000)
account.display()
account.withdraw(10000)
account.display()
