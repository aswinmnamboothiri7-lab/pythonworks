"""Write a program to calculate taxi fare:
   First 5 km → Rs.10/km
   Next 5 km → Rs.8/km
   Remaining → Rs.5/km
   """
distance=int(input ("enter distance "))
fare=0
if distance<=5:
    fare=distance*10
elif distance<=10:
    fare=(5*10)+(distance-10)*8
else:
    fare=(5*10)+(5*8)+(distance-10)*5
print ("total fare:",fare)