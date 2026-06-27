num = int(input("enter num"))
number_copy=num
digit_count=0
while(num!=0):
    digit=num%10
    digit_count=digit_count+1
    num=num//10

total = 0
while(number_copy!=0):
    digit=number_copy%10
    expo=digit**digit_count
    total=total+expo
    number_copy=number_copy//10

print(total)
    