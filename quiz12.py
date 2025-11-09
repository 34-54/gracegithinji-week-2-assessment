#correct password
CORRECR_PASSWORD = "pass123"
#attempts counter
attempts = 0
#maximum attempts allowed
MAX_ATTEMPTS = 3
while attempts < MAX_ATTEMPTS:
    #user input
    user_password = input("Enter your password: ")
    #password verification
    if user_password == CORRECR_PASSWORD:
        print("Access granted.")
        break
    else:
        attempts += 1
        print(f"Incorrect password. You have {MAX_ATTEMPTS - attempts} attempts left.")
if attempts == MAX_ATTEMPTS:
    print("Account locked.")