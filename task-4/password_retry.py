"""1. Password Retry System
   Ask the user to enter a password. Keep asking until they enter the correct password "python123".
"""

correct_password=("python123")
while(correct_password!=0):
    password=(input("enter password..."))
    if correct_password==password:
        print("succesful login...")
        break
    else:
        print(password)

