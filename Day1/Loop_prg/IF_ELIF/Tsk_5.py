subject_marks = int(input("enter marks..."))
avg = int(input("enter avg..."))
if subject_marks < 40:
    print("fail")
    
elif subject_marks >= 40 and avg >=75:
    print("distinction")
elif subject_marks >=40 and avg >= 60:
    print("first class")
else:
    print("pass")

