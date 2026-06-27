purchase_amt = int(input("enter amt...."))

if purchase_amt<1000:
    discount = purchase_amt*0.05

elif purchase_amt<=5000:
    discount = purchase_amt*0.10

else:
    discount = purchase_amt*0.15

print("discount",discount)