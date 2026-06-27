number=int(input("enter number"))
largest=0
smallest=number%10
while(number!=0):
    digit=number%10
    if digit>largest:
        largest=digit
    else:
        digit<smallest
        smallest=digit
    number=number//10
print("largest:",largest)
print("smallest:",smallest)


    