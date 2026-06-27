"""
2. Even Numbers
Using list comprehension, create a list of even numbers from 1 to 20.
"""
num=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
even=[n for n in num if n%2==0]
print(even)