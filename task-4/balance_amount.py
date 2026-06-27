balance=10000
while(True):
    amount=int(input("enter amount..."))
    if amount>balance:
        print("insufficient balance")
        break
    balance=balance-amount
    print("your available balance:",balance)
    
