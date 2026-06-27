"""
2. Student Result System
   - Enter marks for 5 subjects.
   - Calculate total and average.
   - Display grade based on average.
"""
sub1=45
sub2=40
sub3=39
sub4=49
sub5=50
total_marks=(sub1+sub2+sub1+sub4+sub5)
print(total_marks)
average=round(total_marks/5)
print(average)
if average in range(40,51):
    print("A grade")
elif average in range(30,41):
    print("B grade")
elif average in range(20,30):
    print("C grade")
elif average in range(10,20):
    print("D grade")
elif average in range(0,10):
    print("E grade")
else:
    print("invalid")