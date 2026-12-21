def student_details(**kwags):
    print(kwags)

student_details(
    name = "Ram",
    age = 20,
    course = "CSIT"
)

### OR
def std_det(**kwargs):
    for key, value in kwargs.items():
        print(key, ":",value)

std_det(
    name = "Ram",
    age = 20,
    course = "CSIT"
)