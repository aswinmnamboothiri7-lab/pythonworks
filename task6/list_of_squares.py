"""
1. List Comprehension – Squares
Create a list of squares from 1 to 10 using list comprehension.
Expected Output:
[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
"""
num=[1,2,3,4,5,6,7,8,9,10]
squares=[n**2 for n in num]
print(squares)
