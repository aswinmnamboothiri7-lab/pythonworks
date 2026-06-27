number1=int(input("enter a number"))
number2=int(input("enter a number"))
operation=input("enter operation(+,_,*,/):")
match operation:
    case"+":print(f" {number1}+{number2}={number1+number2}")
    case"-":print(f" {number1}-{number2}={number1-number2}")
    case"*":print(f" {number1}*{number2}={number1*number2}")
    case"/":print(f" {number1}/{number2}={number1/number2}")
    case _:print("invalid")