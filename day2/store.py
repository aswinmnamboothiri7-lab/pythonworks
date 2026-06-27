item_price=200
quantity=5
total_price=item_price*quantity
discount=(8/100)*total_price
delivery_charge=47
final_amount=(total_price-discount)+delivery_charge
final_amount=("final amount",final_amount)
print("final price",final_amount)