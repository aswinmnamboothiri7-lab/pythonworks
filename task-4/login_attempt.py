"""
Login System with Attempt Limit
    User gets only 3 attempts to enter correct username and password. If failed, display "Account Locked".
"""
db_name="aswin"
db_password=12345
attempts=0
while(True):
    user_name=(input("enter username"))
    password=int(input("enter passsord"))
    nummber_of_attempts=attempts+1
    if user_name!=db_name and password!=db_password:
        break
print("account locked")
nummber_of_attempts=3
if user_name==db_name and password==db_password:
    print("welcome")