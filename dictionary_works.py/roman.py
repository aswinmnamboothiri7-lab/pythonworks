roman={"I":1,"V":5,"X":10}
roman["C"]=100
roman["D"]=500
roman["M"]=1000

print("keys")
for k in roman:
    print(k)
    
print("values")
for v in roman.values():
    print(v)
print("keys and values")
for k,v in roman.items():
    print(k,v)