"""
Shopping Cart Total
    User enters item prices continuously. Stop when user types "done". Calculate total bill.
"""
total=0
no_of_items=0
while(True):
    i="done"
    item_prices=int(input("enter prices:"))
    if item_prices==i:
        break
    number_of_items=no_of_items+1
    total_price=total+item_prices
print("number of items:",number_of_items)
print ("total price:",total_price)

