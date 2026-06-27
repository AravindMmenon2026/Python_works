"""
syntax:

if condition:
    stmt

elif condition:
    stmt

else:
    stmt
"""

number = int(input("enter number"))

if number>0:
    
    print("number is +ve")

elif number<0:
    print("number is -ve")

elif number==0:
    print("number is equal")

else:
    print("number is invalid")
    
    
