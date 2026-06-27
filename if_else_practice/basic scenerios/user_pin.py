"""
 Store a correct PIN 1234.
   Ask the user to enter PIN.
   Display "Access granted" or "Wrong PIN
"""





pin=1234
enter_pin=(int(input("enter pin")))
if enter_pin==pin:
    print("access granted...")


else:
    print("wrong pin....")