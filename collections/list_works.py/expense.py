expenses=[870,670,780,1200,1300,1400,870]
total=0
for exp in expenses:
    total+=exp
print("total exp ",total)
average=total/len(expenses)
print("average",average)
for exp in expenses:
    if exp>average:
        print(exp)
costly_exp=expenses[0]
for exp in expenses:
    if exp>costly_exp:
        costly_exp=exp
print("costly expenses",costly_exp)
chepest_exp=expenses[0]
for exp in expenses:
    if exp<chepest_exp:
        chepest_exp=exp
print("chepest_exp",chepest_exp)
