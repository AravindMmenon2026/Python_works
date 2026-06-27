
db_username = "django@123"

db_password="Password@123"

username = input("enter username")
password = input("enter password")

#display access granted usename and password are correct else access denied

if db_username==username and db_password==password:
    print("access granted")
else:
    print("denied")
   
      
