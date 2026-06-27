"""

w.a.p showing the sum  of even numbers and display sum of odd numbers 

"""




total = 0
product = 1

for num in range(10,21):
    if num%2==0:
        total=total+num
    else:
        product=product*num

print("even sum",total)
print("odd product",product)

    
