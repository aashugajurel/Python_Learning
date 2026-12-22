stds = [
    {"name":"Ram","marks":80},
    {"name":"Shyam","marks":90},
    {"name":"Hari","marks":50},

]

stds.sort(key=lambda student: student["marks"])
#for descending here
# reverse = True
print(stds)