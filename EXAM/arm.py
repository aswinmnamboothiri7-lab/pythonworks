number=153
count=0
number_copy=number
product=0
while number!=0:
    digit=number%10
    count=count+digit
    number=number//10
while number_copy!=0:
    digit=number_copy%10
    product=digit**count
    number=number//10
    total=+digit
    print(total)