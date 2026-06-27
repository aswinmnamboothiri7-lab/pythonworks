"""
calories=[1200,1500,1700,1800,1900,2100,1900,2000]
# dispaly all consumed calories
# display calories > 1500
# display calories < 1600
# display calories in range(1500,2000)
# display total calorie
# diaplay avg calorie
# list methods
# """
calories=[1200,1500,1700,1800,1900,2100,1900,2000]
for cal in calories:
    print(cal)
print("==========================================================================================")


for cal in calories:
    if cal>1500:
        print(cal)
print("==============================calorie less than 1600==============================================================")
for cal in calories:
   if cal<1600:
       print(cal)
print("==============================calorie in range (1500-2000)=================================================================")
for cal in calories:
    if cal in range(1500,2001):
        print(cal)
print("============================total calorie=====================================================================")
total=0
for cal in calories:
    total=total+cal
print("total calorie:",total)
print("=================================average calorie=============================================================================================")
days=0
for cal in calories:
    days=days+1
    average_calorie=total/days
print("average calorie=",average_calorie)
    