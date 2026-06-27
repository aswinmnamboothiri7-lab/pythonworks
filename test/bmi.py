height=int(input("enter your height cm"))
weight=int(input("enter your weight in kg"))
height_in_mtr=height/100
bmi=weight/height_in_mtr**2
print(bmi)