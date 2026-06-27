#LCM(12, 18) = (12 × 18) / 6 = 216 / 6 = 36
num1=int(input("enter num 1:"))
num2=int(input("enter num 2:"))
gcd=1
smallest_digit=min(num1,num2)
for i in range (1,smallest_digit+1):
    if num1%i==0 and num2%i==0:
        gcd=i
    lcm= round((num1*num2)/gcd)
print ("lcm:",lcm)