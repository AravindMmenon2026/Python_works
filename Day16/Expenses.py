Expenses = [11000,12000,10000,13000,14000,15000]
#display all expenses greater than 13000

print("amt>13.5k")
for amt in Expenses:
    if amt>13500:
        print(amt) 

#display all expenses lesser than 14000
print("amt<14k")
for amount in Expenses:
    if amount<14000:
        print(amount)

print ("all expenses btw 12k to 15k")
for amounts in Expenses:
    if amounts in range(12000,15001):
        print(amounts) 

#Avg = sum/count
