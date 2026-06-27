arr=[2,3,4,5,6]
target = 8
left=0
right = len(arr)-1
arr.sort()

while left<right:
    cur_sum=arr[left]+arr[right]

    if cur_sum==target:
        left+=1
        right-=1
    print(arr[left],arr[right]) 
    
    elif cur_sum<target:
        left+=1
        right
 



        