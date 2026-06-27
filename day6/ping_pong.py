number=(int(input("enter number..")))
if number%15==0:
    print("PINGPONG")

elif number%5==0:
    print("PONG")

elif number%3==0:
    print("PING")

else:
    print("invalid number")