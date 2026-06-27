weight=int(input("enter weight..."))

if weight<18.5:
    print("underweight")
elif weight<25:
    print("normal")
elif weight<30:
    print("overweight")
else:
    print("obese")