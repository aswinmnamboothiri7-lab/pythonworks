"""
Student Grade Calculator
   Create a function that accepts marks and returns grade based on conditions.
"""
def calculate_grade(mark):
   if mark >=90:
      return("A GRADE")
   elif mark in range(71,90):
      return("B GRADE")
   elif mark in range(50,71):
      return("C GRADE")
   elif mark in range(30,51):
      return("D GRADE")
   elif mark<30:
      return("FAILED")
   else:
      return("inavalid")
   
print(calculate_grade(70))
print(calculate_grade(30))
print(calculate_grade(30))