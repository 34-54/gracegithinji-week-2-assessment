#get the score from the user
score=int(input("Enter the test score(0-100):"))
#determine the grade based on score brackets
if score <=80:
    print("Excellent")
elif score <=50:
    print("Good")
elif score<=0:
    print("Needs improvement")
else:
    print("Invalid score entered")                 
    