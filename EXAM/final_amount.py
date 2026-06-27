item_price=750
quantity=4
discount=(10/100)*(item_price*quantity)
delivry_charge=50
total_amount=(item_price*quantity)-discount
if total_amount<2000:
    final_amount=(total_amount+delivry_charge)
    print(final_amount)
else:
    print(total_amount)
