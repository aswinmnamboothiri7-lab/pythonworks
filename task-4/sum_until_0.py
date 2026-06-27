"""
Sum Until Zero
   Ask the user to enter numbers continuously. Stop when they enter 0 and print the total sum.
"""
i=0
sum=0
while(i==0):
    number=(int(input("enter number")))
    if number==i:
        break
    else:    
      sum=sum+number
      number=number
print(sum)