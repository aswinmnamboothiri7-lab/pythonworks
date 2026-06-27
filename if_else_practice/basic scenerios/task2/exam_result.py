"""
Write a program to check exam result:
   If any subject mark < 40 → Fail
   If all ≥ 40 and average ≥ 75 → Distinction
   If average ≥ 60 → First Class
   Else → Pass
"""
mark=int(input("enter your marks"))
number_of_subjects=(int(input("enter number of subjects")))
average=(mark/number_of_subjects)
if mark<40:
    print("fail")
elif
