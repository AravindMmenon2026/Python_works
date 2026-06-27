total = 0
product = 1

for num in range(10,20):
    if num%2==0:
        product=product*num
    else:
        total=total+num
print("even product",total)
print("odd sum",total)
    