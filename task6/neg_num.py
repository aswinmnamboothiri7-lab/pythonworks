"""
9. Replace Negative Numbers
Replace negative numbers with 0 using list comprehension.

nums = [5, -2, 7, -8, 10, -1]
"""

nums = [5, -2, 7, -8, 10, -1]
replaced_with_0=[0 if n<0 else n for n in nums  ]
print(replaced_with_0)