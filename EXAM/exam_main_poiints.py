"""
1. multiplication table of number up to 10
2. extract digit 
3. largest digit in a number
4. smallest digit in a number
5. second largest digit in a number
6. armstrong number
7. prime number
8. gcd
9.leap year
"""
number=int (input("enter a number"))#3
multiply=1#1
while (multiply <=10): #1<=10 upto 10<=10
    print (number,"*",multiply,"=",number*multiply) #3,"*",multiply,"=",3*1
    multiply=multiply+1 #1+1=2

number=234
count=0
while (count!=0):
    digit=number%10
    print(digit)
    number=number//10
