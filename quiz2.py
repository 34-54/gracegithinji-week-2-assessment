#input collection
name=input("Enter your name:")
age=input("Enter your age:")
age=int(input("user_age:"))
#fee determination based on age brackets
if age <12:
    fee=100
    print("Hello",name,"your entry fee is",fee)
elif age <18:
    fee=200
    print("Hello",name,"your entry fee is",fee)
else:
    fee=300
    print("Hello",name,"your entry fee is",fee) 
#output generation
print(f"{name} pays {fee}KES for admission")           