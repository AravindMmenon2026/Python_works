""""

Set:mutable by using another set only,updation can't be done using indexing. 

class set:
    def union(self,element):Removes duplicates by comparing 2 sets.
    def intersection(self,set):will return common elemnts of 2 sets.  
    def difference(self,set):will return elements of Set A after deleting elements of Set B. 
    def is_superset():
    def is_subset():
    
"""
set_a= {10,20,30,40}
set_b= {30,40,100,200}

union_set=set_a.union(set_b)
print("union_set",union_set)

intersection_set=set_a.intersection(set_b)
print("intersection_set",intersection_set)

difference_set=set_a.difference(set_b)
print("difference_set",difference_set)

print(set_a.issuperset(set_b))
print(set_b.issubset(set_a))