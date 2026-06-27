"""
Write a program to check shopping delivery:
   Order amount > 2000 → Free delivery
   1000–2000 → Rs.50 delivery
   <1000 → Rs.100 delivery
"""
amount= int(input ("enter bill amount"))
if amount>2000:
    print("free delivery")
elif amount<=2000 and amount>1000:
    print("RS.50 delivery")
else :
    print("RS.100 delivery")