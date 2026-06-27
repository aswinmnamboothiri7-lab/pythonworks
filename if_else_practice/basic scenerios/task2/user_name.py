user_name_given="google"
password_given="google123"
user_name=(input("enter username..."))
password=(input ("enter password"))
if user_name ==user_name_given and password==password_given:
    print("login successfull")

elif user_name==user_name_given and password!=password_given:
    print("incorrect password")

else:
    print("user not found")