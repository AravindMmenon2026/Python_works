"""

Anonymous function with single expression


"""

cube=lambda n:n**3
print(cube(6))

add= lambda num1,num2:num1+num2

print(add(100,200))

sub=lambda num1,num2:num1-num2
print(sub(100,50))

odd_even=lambda num:"even" if num%2==0 else "odd"
print(odd_even(3))

square=lambda n:n**2
print(square(6))

largest_num=lambda num1,num2:num1 if num1>num2 else num2 
print(largest_num(100,70))

min_two=lambda num1,num2:num1 if num1<num2 else num2
print(min_two(19,100))

print(pow(10,3))
print(round(10.37,1))
print(round(10.32,1))
print(abs(-10))