student = {
    "name" : "Aasish",
    "age" : 20,
    "couse" : "Csit",
    "marks" : 86
}

#Accessing
print(student["name"])
print(student.get("age"))

#adding
student["city"] = "KTM"

#updating
student["marks"] = 90

# Removing
del student["age"]

#membership (check keys)
print("name" in student)

#length

print(len(student))
print(student)
