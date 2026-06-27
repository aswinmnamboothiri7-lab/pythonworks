"""
4. Password Validation
   - Ask the user to enter a password.
   - Keep asking until the password meets the required conditions.
"""
crct_password
while  (crct_password!=0):
    password=input("enter password")
    if password==crct_password:
        print("successful")
        break
    else:
        print(password)