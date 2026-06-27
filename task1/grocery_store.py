rice=5
rice_per_kg=60
sugar=2
sug_per_kg=45
oil=1.5
per_litre=150
total_bill=(rice*rice_per_kg)+(sugar*sug_per_kg)+(oil*per_litre)
discount=100 if total_bill >500 else 0
final_bill=total_bill-discount
print("final bill:",final_bill)


