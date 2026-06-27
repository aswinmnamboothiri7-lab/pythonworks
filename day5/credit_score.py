spending_score=(int(input("enter your score")))
if spending_score<=579 and spending_score>300:
    print("poor")

elif spending_score<= 669 and spending_score>580:
    print("fair")

elif spending_score<= 739 and spending_score>670:
    print("good")

elif spending_score<= 799 and spending_score>740:
    print("very good")

elif spending_score<= 850 and spending_score>800:
    print("excellent")

else:
    print("invalid score..")