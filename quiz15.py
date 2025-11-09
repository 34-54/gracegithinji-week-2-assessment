#given data
myfamily = {
    "father": {"name": "john", "year": 1985},
    "mother": {"name": "jane", "year": 1990},
}
#user input
family_member = input("Enter 'father' or 'mother': ").strip().lower()
#check if input is valid
if family_member == "father":
    print(f"Name: {myfamily['father']['name']}")
    print(f"Year of Birth: {myfamily['father']['year']}")
elif family_member == "mother":
    print(f"Name: {myfamily['mother']['name']}")
    print(f"Year of Birth: {myfamily['mother']['year']}")
else:
    print('family member not found')        