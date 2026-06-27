Expenses=[870,670,780,1200,1300,1400,870]
total=0
for exp in Expenses:
    total+=exp
print("total exp",total)

avg= total/len(Expenses)
print("AVG",avg)

#display expenses where expense>avg expense.

for exp in Expenses:
    if exp>avg:
        print(exp)

#Costly_exp?

costly_exp=Expenses[0]
for exp in Expenses:
    if exp>costly_exp:
        costly_exp=exp
print("costly exp",costly_exp)

#Cheapest_exp?
cheapest_exp=Expenses[0]
for exp in Expenses:
    if exp<cheapest_exp:
        cheapest_exp=exp
print("cheapest exp",cheapest_exp)