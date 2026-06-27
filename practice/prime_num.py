number=int(input("enter number"))
prime_number=True
for i in range(2,number):
    if number%2==0:
        prime_number=False
else:
    print(prime_number)