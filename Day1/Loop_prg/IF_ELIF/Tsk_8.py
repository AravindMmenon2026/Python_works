order_amt=int(input("enter order amt"))

if order_amt>2000:
    print("free delivery")
elif order_amt>=1000:
    print("rs.50 delivery charge")
else:
    print("rs.100 delivery charge")