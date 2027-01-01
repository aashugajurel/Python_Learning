import re

ph = input("Enter a phone number :")

pattern = r"\d{10}$"

if re.fullmatch(pattern,ph):
    print("number validated")

else:
    print("Numbe invalidated")