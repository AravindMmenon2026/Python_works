#display count of odd and even numbers 

odd_count=0
even_count=0
limit=(int(input("enter limit")))
for limit in range(1,1+limit):
    if limit%2==0:
        even_count+=1
    else:
        odd_count+=1
print("even_count=",even_count)
print("odd_count=",odd_count)
    
    