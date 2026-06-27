numbers=[10,11,12,7,8,9,12,13]
odds=[]
for num in numbers:
    if num%2!=0:
        odds.append(num)
print(odds)
#display mean 
sum=0
for num in numbers:
    sum+=num
count=len(numbers)
mean=sum/count
print("mean=",mean)

#to find median
numbers.sort()
length=len(numbers)-1
mid=length//2
print("median",numbers[mid])
#find the mode
