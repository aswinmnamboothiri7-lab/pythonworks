"""
Write a program to calculate bank interest:
    Age < 18 → 4%
    18–60 → 6%
    >60 → 8%
"""
amount=(int(input("enter amount")))
age= int(input("enter your age" ))
years=int(input("enter number of years depositing"))
if age<18:
    interest=amount*4*years
    print("interest:",interest)
elif age in range(18,61):
    interest=amount*6*years
    print("interest:",interest)
else :
    interest=amount*8*years
    print("interest:",interest)