import re

email = input("Enter your email :")

pattern = r"^[\w.-]+@[\w.-]+\.\w+$"

if re.fullmatch(pattern,email):
    print("Valid Email format")

else:
    print("Invalid email format")