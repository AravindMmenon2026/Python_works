num1=36
num2=3
num3=86

smallest_num=min(num1,num2,num3)

gcd=1

for i in range(1,smallest_num+1):
    if num1%i==0 and num2%i==0 and num3%i==0:
        gcd=i
print(gcd)
    