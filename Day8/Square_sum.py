number = 123
total = 0
while(number!=0):
    last_digit=number%10
    square = number**2
    total=total+square
    number=number//10
print(total)
    