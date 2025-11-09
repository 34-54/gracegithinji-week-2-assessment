#define stored email and password
stored_email="user@example.com"
stored_password="12345"
#get the user's attempts
entered_email=input("Enter your email:")
entered_password=input("Enter your password:")
#check if correct
if entered_email==stored_email and entered_password==stored_password:
    print("Login successful!")
else:
    print("invalid credentials!")