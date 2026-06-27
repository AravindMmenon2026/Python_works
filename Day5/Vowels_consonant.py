char = input("enter character").lower()#FOR CONVERTING CHARACTER TO LOWER CASE

match char : 
   case 'a'|'e'|'i'|'o'|'u':print("vowel")
   case _:print("consonant")
    