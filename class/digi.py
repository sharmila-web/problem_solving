'''
Create a class called EWallet to manage a digital payment account.

1. Attributes in __init__:
account_holder (string, e.g., "Muthupandi")
balance (integer, e.g., starting at 500)
2. Methods to write:
• add_fund(amount): Adds amount to balance and prints: "Added ₹[amount]. New balance: ₹[balance]".
• withdraw_fund(amount): Checks if there is enough money in balance.
If balance >= amount: Subtracts amount from balance and prints: "Withdrew ₹[amount]. Remaining balance: ₹[balance]".
                       If balance < amount: Prints: "Insufficient balance! Cannot withdraw ₹[amount]".
'''


class Ewallet:
    def __init__(self,account_holder,balance):
        self.account_holder=account_holder
        self.balance=balance

    def add_fund(self,amount):
        self.balance=self.balance +amount
        print("Amount added")
        print("your new bank balance is",self.balance)
    
    def withdraw_fund(self,amount):
        if amount > self.balance:
          
           print( "Insufficient balance! Cannot withdraw ₹",amount)
        else:
            self.balance=self.balance - amount
            print("amount debited")
            print("your current bank balance is",self.balance)
final=Ewallet("sharmi",200)
final.add_fund(100)
final.withdraw_fund(1000)

