purchase_amount=int (input("enter amount"))
if purchase_amount<1000:
    amount=(5/100)*purchase_amount
    print("discount:",amount)
elif purchase_amount>1000 or purchase_amount<=5000:
    discount=(10/100)*purchase_amount
    print("discount amount:",discount)
    
else:
     purchase_amount>5000
     discount=(15/100)*purchase_amount
     print("discount amount:",discount)