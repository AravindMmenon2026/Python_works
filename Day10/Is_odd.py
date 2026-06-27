#Create a function is_odd return true if number is odd else return false.

def is_odd(num):
    if num%2!=0:
        return True
    else:
        return False
    
res = is_odd(8)
print(res)