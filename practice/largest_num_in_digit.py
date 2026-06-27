number=567
largest=0

while (number!=0):
    digit=number%10
    number=number//10
    print(digit)
    if digit>number:
        largest=digit
    print(largest)