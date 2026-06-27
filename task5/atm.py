"""
ATM Balance Checker
   Write functions for deposit, withdrawal, and balance checking in an ATM system.
"""
balance=1000
def deposit(amount):
     updated_balance=balance+amount
     new_balance=("new balance",updated_balance)
     print("updated balance:",new_balance)
     return new_balance
     
def withdrawel(amount):
     if amount>balance:
          print("insufficient balance")
      
     else:
          balance=balance-amount
          new_balance=balance
          print(new_balance)
          return withdrawel
def check_balance():
     print("current balance:",balance)
     return check_balance
deposit(300)
withdrawel(200)
check_balance()