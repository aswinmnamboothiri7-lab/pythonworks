height_in_cm=int(input("enter your height"))
weight_in_kg=int(input("enter your weight"))
height_in_metre=(height_in_cm/100)
bmi=weight_in_kg/(height_in_metre**2)
print (bmi)
bmi=round(bmi)
if bmi <19:
    print("under weight")

elif bmi in range(19,25):
    print("normal weight")

elif bmi in range(25,30):
    print("over weight")

else:
    print("obese")

