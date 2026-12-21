def check_age(age):

    if (age < 0 or age>100) :
        return "Invalid Age"
    if age >= 18:
        return "Vote karloo bete"

    return "Sorry kiddo "

print(check_age(20))
print(check_age(15))
print(check_age(-5))
print(check_age(108))