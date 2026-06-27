"""
collections
list and methods

"""





nums=[10,11,12,11,13,14,15]

num_dict={}

for n in nums:
    num_dict[n]=nums.count(n)
print (num_dict)
for k,v in num_dict.items():
    if v>1:
        print(k)