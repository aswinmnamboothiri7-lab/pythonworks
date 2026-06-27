number=123
sum=0
while(number!=0):
    last_digit=number%10
    square=last_digit**2
    sum=sum+square
    number=number//10

print(sum)