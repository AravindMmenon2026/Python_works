num = int(input("enter num"))

if (num%15==0):
    print("pingpong")
elif num%5==0:
    print("pong")
elif num%3==0:
    print("ping")
else:
    print("invalid number")