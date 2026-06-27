"""
 Multiplication Table Function
   Write a function that prints the multiplication table of a given number.
"""
def multiplication_table(number):
    i=1
    while i<=10:
        print (number, "*" ,i, "=",number * i)
        i=i+1
multiplication_table(3)

multiplication_table(7)