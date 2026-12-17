student = {
    "name" : "Ram",
    "age" : 20,
    "course" : "CSIT"
}
print(student.keys())
print(student.values())
print(student.items())

#get
print(student.get("name"))
print(student.get("address", "Not avaiable"))

#update
student.update({"age":21,"city":"Nepal"})


#setDefault
student.setdefault("college","TU")

#pop
student.pop("age")

#popu item
student.popitem()

#copy
new_student = student.copy()

#clear
new_student.clear()

print(student)
print(new_student)

