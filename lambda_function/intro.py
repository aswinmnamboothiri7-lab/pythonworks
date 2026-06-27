"""
anonymus function with single expression
"""
cube=lambda num :num**3
print(cube(3))
odd_or_even=lambda num:("even") if num%2==0 else ("odd")
print(odd_or_even(10))
add=lambda num1,num2: num1+num2
print(add(100,200))
subtraction=lambda num1,num2:num1-num2
print(subtraction(100,80))
square=lambda num:num**2
print("square",square(25))
largest=lambda num1,num2:num1 if num1>num2 else num2
print(largest(200,100))
minimum=lambda n1,n2:n1 if n1<n2 else n2
print(minimum(10,12))