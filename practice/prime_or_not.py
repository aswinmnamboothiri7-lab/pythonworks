number=678
largest=0
while (number!=0):
    digit=number%10
    if digit>number:
        largest=digit
        number=number//10
print(largest)
