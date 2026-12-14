name = input("Enter student name : ")
roll = int(input("Enter ur roll no : "))

sub1 = float(input("Enter marks in subject 1 :"))
sub2 = float(input("Enter marks in subject 2 :"))
sub3 = float(input("Enter marks in subject 3 :"))
sub4 = float(input("Enter marks in subject 4 :"))
sub5 = float(input("Enter marks in subject 5 :"))

total = sub1 + sub2 +sub3 + sub4 + sub5

average = total/5

print("\n     Marksheet")
print(f"Student Name : {name}")
print(f"Roll Number : {roll}")
print(f"Total Marks : {total}")
print(f"Average : {average}")