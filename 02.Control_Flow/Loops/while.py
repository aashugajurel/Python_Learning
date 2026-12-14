i = 1
while i<= 5 :
    print(i)
    i += 1


#Exmple

n = int(input("Enter a number : "))

a = 1
total = 0

while a <= n:
    total += a
    a += 1

print("Sum : ",total)

#Password verification

password = ""
while password != "python222":
    password = input("Enter password : ")

print("Access Granted buddy")
