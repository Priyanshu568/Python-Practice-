import re 


phone_number = input (" Enter your Phone Number :")

if re.match(r"^\d{3}-\d{3}-\d{4}$", phone_number ):
    print("Valid Phone Number")
else:
    print("Invalid Phone Number .")