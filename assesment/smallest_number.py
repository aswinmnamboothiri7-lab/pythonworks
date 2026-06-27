number= int(input("enter a number..."))
smallest=number%10
while(number!=0):
    digit=number%10
    if digit<smallest:
        smallest=digit
    number=number//10
print(smallest)
