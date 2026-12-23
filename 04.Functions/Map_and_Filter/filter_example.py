stds = [
    {"name" : "Aasish","marks":88},
    {"name" : "PPPPP","marks":98},
    {"name" : "AAAAA","marks":68},
]

passed = filter(
    lambda student:student["marks"] >= 70,
    stds
)
print(list(passed))