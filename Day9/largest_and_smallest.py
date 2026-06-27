number=int(input("enter a num"))
largest=0
smallest=number%10
while(number!=0):
    digit=number%10
    if digit>largest:
        largest=digit
    if digit<smallest:
        smallest=digit
    number=number//10
print("largest",largest) 
print("smallest",smallest)

