"""
number = ?

display PING  if number / by 3
display PONG  if number / by 5
display PINGPONG  if number / by 15
INVALID NUMBER OTHERWISE

"""

number = int(input("enter number"))

if number%15==0:
    print("pingpong")
elif number%5==0:
    print("pong")
elif number%3==0:
    print("ping")
else:
    print("invalid number")