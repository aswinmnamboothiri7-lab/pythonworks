score=(int(input("enter your score here...")))
if score in range(300,580):
    print("poor...")
elif score in range(580,670):
    print("fair")
elif score in range(670,740):
    print("good")
elif score in range(740,800):
    print("very good..")
elif score in range(800,851):
    print("excellent")
else:
    print("invalid")