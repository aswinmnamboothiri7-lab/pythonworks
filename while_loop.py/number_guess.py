import random
db_number=random.randint(1,10)
attempt_count=0
while(True):
    if attempt_count==3:
        print("you are failed to guess the number..")
        break
attempt_count=attempt_count+1
guess=int(input("guess a number..."))
if guess==db_number:
    print("you won....")
else:
    print("try again...")              