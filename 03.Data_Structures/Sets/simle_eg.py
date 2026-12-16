python_students = {"Ram","Hari", "Shyam"}
django_students = {"Hari", "Sita","Ram"}

# Students enrolled in both courses
print(python_students & django_students)

# Students enrolled in at least one course
print(python_students | django_students)

# Students only in Python
print(python_students - django_students)