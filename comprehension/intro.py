numbers=[2,4,6,8,10]
squares=[num**2 for num in numbers]
print(squares)
cubes=[num**3 for num in numbers]
print(cubes)
add2=[ num+2 for num in numbers]
print(add2)
evens=[ num for num in numbers if num%2==0]
print(evens)
odds=[ num for num in numbers if num%2!=0]
print(odds)