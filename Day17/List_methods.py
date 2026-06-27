"""
Class list:

    def append(self,object)#add object at end of the list
    def insert(self,object)#adds object in specified index
    def pop(self,object)#removes object from specified index
    def remove(self,element)removes first occurence of specified element
    def index(self,element) returns index position of first occurence of element
    def count(self,element) returns number of occurence of element
    def reverse(self):reverses the list
    def sort():sorts the list in alphebatical order.
    def sort(self,reverse=True)#



"""

orders=["tea","coffee","juice","tea","dosa"]
orders.append("friedrice")
print("orders")
orders.insert(2,"idly")
print(orders)
orders.pop(2)
print(orders)
orders.remove("friedrice")
print(orders)
pos= orders.index("coffee")
print(pos)
frequency=orders.count("tea")
print(frequency)
orders.reverse()
print(orders)
orders.sort()
print(orders)
orders.sort(reverse=True)
print(orders)