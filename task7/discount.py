"""
3. Online Shopping Discount
   - Enter purchase amount.
   - Apply discount based on purchase value.
   - Display final amount.
"""
amount=int(input("enter amount"))
discount=((50/100)*amount) if amount>=1000 else 0
final_amount=amount-discount
print("final amount :",final_amount)