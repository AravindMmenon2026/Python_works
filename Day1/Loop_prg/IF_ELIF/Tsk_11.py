age=int(input("enter age"))
day = input("enter day")
if age<18:
    price =100
elif age<=60:
    price=200
else:
    price = 150
if day=="weekend":
    price=price+50
print("ticket price",price) 