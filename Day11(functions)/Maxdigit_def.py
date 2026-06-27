def max_digit(num):
    result = 0 
    while(num!=0):
        digit = num%10

        if digit>result:
            result = digit
        num=num//10


    return result

print (max_digit(90)) #9
print (max_digit(340)) #4