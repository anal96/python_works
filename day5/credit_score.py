credit_score=int(input("Enter your credit score..:"))

if credit_score<=850 and credit_score>800:
    print("Excellent")

elif credit_score<799 and credit_score>740:
    print("Very good")

elif credit_score<739 and credit_score>670:
    print("Good")

elif credit_score<669 and credit_score>580:
    print("Fair")

elif credit_score<579  and credit_score>300:
    print("Poor")

else:
    print("Invalid input")