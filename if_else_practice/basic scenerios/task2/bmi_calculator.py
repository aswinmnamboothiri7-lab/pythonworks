"""
Write a program to check BMI category:
   <18.5 → Underweight
   18.5–24.9 → Normal
   25–29.9 → Overweight
   ≥30 → Obese
"""
height= int(input("enter your heightin cm")) 
weight_in_kg= int(input("enter your weight in kg")) 
height_in_metre=(height/100)
bmi=(weight_in_kg/height_in_metre**2)
if bmi<18.5:
    print("under weight")
elif bmi in range(18.5,25.9):
    print("normal weight")
elif bmi in range(25,30.9):
    print("overweight")
else :
    print("obese")