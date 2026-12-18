
name = input("Enter student name: ").strip().title()
address = input("Enter address: ").strip().title()
course = input("Enter course: ").strip().upper()

print("\n--- Student Information ---")
print(f"Name: {name}")
print(f"Address: {address}")
print(f"Course: {course}")


subjects = ["Python", "Java", "C++", "DBMS", "Networking"]
marks = [85, 78, 90, 82, 75]

subjects.append("Statistics")
marks.append(88)

print("\n--- Subjects and Marks ---")

for i in range(len(subjects)):
    print(f"{subjects[i]}: {marks[i]}")

total = sum(marks)
average = total / len(marks)

print("Total Marks:", total)
print("Average:", average)

marks.sort()
print("Sorted Marks:", marks)


student_profile = (101, "Tribhuvan University", 5)

student_id, college, semester = student_profile

print("\nStudent Profile ")
print("Student ID:", student_id)
print("College:", college)
print("Semester:", semester)


enrolled_subjects = {"Python", "Java", "DBMS"}

enrolled_subjects.add("Networking")
enrolled_subjects.remove("Java")

available_subjects = {"Python", "Java", "C++", "DBMS"}

print("\nSubject Management")
print("Enrolled:", enrolled_subjects)
print("Available:", available_subjects)

print("Union:", enrolled_subjects.union(available_subjects))
print("Intersection:", enrolled_subjects.intersection(available_subjects))


student = {
    "name": name,
    "address": address,
    "course": course,
    "age": 20,
    "marks": marks,
    "college": college
}

print("\nDictionary Operations ")

# Keys
print("Keys:", student.keys())

print("Values:", student.values())

print("Items:", student.items())

print("Student Name:", student.get("name"))
print("Student Age:", student.get("age"))

student.update({"age": 21})


student.pop("address")

print("Updated Student:", student)


print("\n STUDENT REPORT ")

print(f"Name: {student['name']}")
print(f"Age: {student['age']}")
print(f"Course: {student['course']}")
print(f"College: {student['college']}")
print(f"Student ID: {student_id}")
print(f"Semester: {semester}")

print("\nSubjects and Marks:")

for i in range(len(subjects)):
    print(f"{subjects[i]}: {marks[i]}")

print(f"\nTotal Marks: {total}")
print(f"Average Marks: {average}")

print("\n====================================")
