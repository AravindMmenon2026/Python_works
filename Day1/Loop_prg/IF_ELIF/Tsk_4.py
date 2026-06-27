side1 = int(input("enter length..."))
side2 = int(input("enter length..."))
side3 = int(input("enter length..."))
side4 = int(input("enter length..."))
if side1 == side2 == side3 == side4:
    print("triangle is equilateral")

elif side1 == side2 or side1 == side3 or side1==side4 or side2 == side3 or side2 == side4 or side3 == side4:
    print("triange is isosceles")

else:
    print("triangle is scalene")
