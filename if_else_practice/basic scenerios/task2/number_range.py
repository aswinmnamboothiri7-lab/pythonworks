"""Write a program to check number range:
    1–50 → "Low"
    51–100 → "Medium"
    >100 → "High"
    Otherwise → "Invalid input"
    """
number=int(input("enter number"))
if number<=50 and number>=1:
    print("low")
elif number<=100 and number>=51:
    print("medium")
elif number>100:
    print("high")
else:
    print("invalid input")
    