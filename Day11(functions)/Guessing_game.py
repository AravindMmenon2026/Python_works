import random 

db_num = random.randint(1,10)

attempt=0

while(True):

    attempt += 1

    user_input = int(input("enter number"))
    if db_num == user_input:

        print("yeah..")
        break
    if attempt==3:

        print("over")
        break

   