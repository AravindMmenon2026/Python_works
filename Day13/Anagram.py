Word1="fired" 
Word2="fried"

anagram = True

for ch in Word1:
    if Word1.count(ch)!=Word2.count(ch):
        anagram=False
        break
print(anagram)

