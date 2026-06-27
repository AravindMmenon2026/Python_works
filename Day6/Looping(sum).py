Start = int(input("enter start limit"))
stop = int(input("enter stop limit"))

total = 0 

for num in range(Start,stop+1):

    total = num + total
print(total)