"""
Maximum Number Finder
Create a function that accepts two numbers and prints the greater number.
"""
def max_number(number):
    result=0
    while number!=0:
        digit=number%10
        if digit>result:
            result = digit
            number=number//10
            return result
print (max_number(234))
print (max_number(549))
print (max_number(256))
