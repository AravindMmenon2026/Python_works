credit_score = int(input("enter credit score"))

if credit_score<=850 and credit_score>800:
    print("excellent")
elif credit_score<=799 and credit_score>740:
    print("very good")
elif credit_score<=739 and credit_score>670:
    print("good")
elif credit_score<=669 and credit_score>580:
    print("fair")
elif credit_score<=579 and credit_score>300:
    print("poor")
else:
    print("invalid")