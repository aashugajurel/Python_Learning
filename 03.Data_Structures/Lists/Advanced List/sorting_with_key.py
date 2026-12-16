students = [
    {"name" : "Ram","marks":80},
    {"name" : "Shyam","marks":90},
    {"name" : "Hariharan","marks":85}
]

students.sort(key = lambda student : student["marks"])

print(students)