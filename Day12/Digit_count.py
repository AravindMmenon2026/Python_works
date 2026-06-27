def digit_count(text):    
    count=0
    for ch in text:
        if ch.isdigit():
            count+=1

    return count
print(digit_count("abc345"))
print(digit_count("iii23"))

"""

text="hello! word123 python

alphanhumeric count


"""
