#display all consumed calories.

calories=[1200,1500,1700,1800,1900,2100,1900,2000]
print("calories consumed====")
for cal in calories:
    if cal in range(1200,2101):
        print(cal)

#display calories>1500
print("calories>1500")
for cal in calories:
    if cal>1500:
        print(cal)

#display calories<1600
print("calories<1600")
for cal in calories:
    if cal<1600:
        print(cal)

#display calories in range of 1500 to 2000
print("calories in range of 1500 to 2000")
for cal in calories:
    if cal in range(1500,2001):
        print(cal)

#display total calories & average calories
day1=1200
day2=1500
day3=1700
day4=1800
day5=1900
day6=2100
day7=1900
day8=2000
total_calories = day1+day2+day3+day4+day5+day6+day7+day8
avg_calories= total_calories/8
print("total_calories",total_calories)
print("avg_calories",avg_calories)
    
        
