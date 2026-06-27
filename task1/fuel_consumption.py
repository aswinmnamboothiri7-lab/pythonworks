distance_travelled=180
petrol_used=6
petrol_price_per_litre=110
mileage=(distance_travelled/petrol_used)
total_petrol_cost=(petrol_used*petrol_price_per_litre)
cost_per_km=(petrol_price_per_litre/mileage)
print("mileage:",mileage,"km")
print("total cost of petrol used:",total_petrol_cost)
print("cost per km:",cost_per_km)