"""4. Ask the user to enter a password.
   Display "Valid password" if its length is at least 8 characters, otherwise "Too short".
"""




number=(input("enter your password..."))
if len(number)>= 8 :
    print("valid password...")

else:
    print("too short...")