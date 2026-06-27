number = int(input("enter  a number"))
total = 1
while(number!=0):
    digit=number%10
    total=digit*total
    number=number//10
print(total)