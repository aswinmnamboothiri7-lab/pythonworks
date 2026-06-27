"""
10. Vowel Filter
Using list comprehension, extract only vowels from a string.

text = "luminar technolab"
"""
text = "luminar technolab"
v="a","e","i","o","u"
vowel_filter=[t for t in text  if t in v]
print(vowel_filter)