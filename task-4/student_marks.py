"""
. Student Marks Entry
   Keep asking marks for students. Stop when user enters -1. Display total students and average marks.
"""
marks=0
total=0
number_of_students=0
while(True):
    marks_entered=int(input("enter marks"))
    if marks_entered==-1:
        break
    number_of_students=number_of_students+1
    total_marks=marks+(marks_entered*number_of_students)
    average=total_marks/number_of_students
print("number of students:",number_of_students)
print("average marks:",average)
