numbers=[10,11,12,7,8,9,10,11,15]

#display mean
#display median 
#display mode
#====mean====

sum=0
for num in numbers:
    sum=sum+num
count=len(numbers)
mean=sum/count
print("mean",mean)

#Median

numbers.sort()
print(numbers)
length = len(numbers)-1
mid=length//2
print("median",numbers[mid])

#Mode
max_frequent_count= numbers.count(numbers[0])

max_frequent_number = numbers[0]

for num in numbers:
    if numbers.count(num)>max_frequent_count:
        max_frequent_count=numbers.count(num)
        max_frequent_number=num
print(max_frequent_number,"==mode==")












