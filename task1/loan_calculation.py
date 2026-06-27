loan_amount=50000
interest_per_year=10
time_period=2
total_interest=(loan_amount*interest_per_year*time_period)/100
total_amount=loan_amount+total_interest
monthly_payment=(total_amount/time_period)/12
print("total_interest:",total_interest)
print("total_amount:",total_amount)
print("monthly payment:",monthly_payment)