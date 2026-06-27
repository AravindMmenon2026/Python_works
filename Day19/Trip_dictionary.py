trip= {
    "anal":2000,
    "aravind":1800,
    "aswin":2500,
    "jirthish":750,    
}

trip["rohan"]=500 #add a new key value pair
trip["anal"]+=1000#update
trip["aswin"]+=1000#update
trip["aravind"]+=1000#update

for k in trip:

    print(k,"=>",trip[k])

#total expense
total=0
for k in trip:
    v = trip[k]
    total+=v
print("total expense",total)