trip={
    "anal":2000,
    "aravind":1800,
    "aswin":2500,
    "jitheesh":750

}
total=0
trip["rohan"]=500
trip["anal"]+=1000
trip["aswin"]-=500
for k in trip:
    v=trip[k]
    total+=v
print("total exepense",total)