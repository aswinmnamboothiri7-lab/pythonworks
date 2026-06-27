n=int(input("enter number"))
sum=0
for num in range(1,n+1):
    sum=sum+num
    num+=num
print(sum)