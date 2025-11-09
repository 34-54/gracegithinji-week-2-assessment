#user input
user_input = input("enter any value:")
#print the raw input
print(f"raw input: {user_input}")
#determination
if user_input.isdigit():
    print("data type: int")
#if it can be converted to float
elif user_input.replace('.','',1).replace('-','',1).isdigit() :
    print("data type: float")
else:
    print("data type: string")        