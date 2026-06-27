data_per_day=2
plan_validity=28
total_data=(data_per_day*plan_validity)
data_if_uses_one_point_five=(data_per_day-.5)*plan_validity
print("total data:",total_data)
print("data if uses 1.5 per day:",data_if_uses_one_point_five)
