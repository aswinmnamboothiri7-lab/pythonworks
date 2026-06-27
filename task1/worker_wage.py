earnings_per_day=500
full_work_day=20
half_work_day=5
payment_of_full_workingday=(earnings_per_day*full_work_day)
payment_of_half_workingday=(earnings_per_day/2)*half_work_day
total_payment=(payment_of_full_workingday)+(payment_of_half_workingday)
print("total payment:",total_payment)