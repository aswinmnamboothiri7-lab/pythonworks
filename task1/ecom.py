item_price=750
quantity=4
discount=(10/100)*750
total_after_dis=(item_price*quantity)+discount
delivery_charge= 50 if total_after_dis <2000 else 0
total=total_after_dis+delivery_charge
print("total amount:",total)
