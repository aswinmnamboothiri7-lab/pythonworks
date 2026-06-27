"""
8. Store a correct OTP 5678.
   Ask user to enter OTP.
   Display "Verified" or "Invalid OTP".
"""



otp=5678
enter_otp=(int(input("enter otp....")))
if enter_otp==otp:
    print("verified")


else:
    print("invalid OTP...")