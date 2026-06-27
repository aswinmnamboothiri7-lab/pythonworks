number=int(input("enter a number"))
if number%15==0:
    print("fizzbuzz")
elif number%5==0:
    print("fizz")
elif number%3==0:
    print("buzz")
else:
    print("invalid number")