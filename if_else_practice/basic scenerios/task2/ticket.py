""" 
Write a program for movie ticket pricing:
    Age < 12 → Rs.100
    12–60 → Rs.200
    >60 → Rs.150
    Weekend → add Rs.50 extra
 """
age=(int(input("enter your age")))
day=(input("enter day(weekday/weekend)"))
if age<12:
    price=100
elif age <60 and age>=12:
    price=200
else:
    price=150

if day =="weekend":
    price=price+50
print(price)