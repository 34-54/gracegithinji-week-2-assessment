#given dictionary
user_profiles = {
    "name": "jane_doe",
    "email": "jane@example.com",
    "verified": False
}
#user input
user_input = input("has the user verified their account? (yes/no): ").strip().lower()
#conditions
if user_input == "yes":
    user_profiles["verified"] = True
    print("user_profiles.")
else:
    print("verification pending.")    