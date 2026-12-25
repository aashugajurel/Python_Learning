'''Encapsulation is the process of combining data and methods into a single unit and controlling access to that data.

Python uses naming conventions to indicate different levels of access.
Three types of attributes
Type	    Syntax	    Meaning

Public	      name	    Accessible from anywhere
Protected	 _name	    Intended for internal use and subclasses
Private  	 __name	    Name-mangled to discourage direct access'''


class BankAccount:
    def __init__(self,balance):
        self.owner = "Aasish"
        self._acc_type = "Savings"
        self.__balance = balance

    def show_balance(self):
        print("Balance:",self.__balance)

    def deposit(self,amount):
        if amount>0:
            self.__balance += amount

account = BankAccount(500000)

print(account.owner)
print(account._acc_type)

account.deposit(20000)
account.show_balance()

''' owner is public.
_account_type is protected by convention
_balance is private through name mangling
show_balance() and deposit() provide controlled access.'''