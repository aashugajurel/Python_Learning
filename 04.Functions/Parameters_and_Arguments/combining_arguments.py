def employee(name,*skills,**details):
    print("Name : ",name)
    print("Skills :",skills)
    print("Details",details)

employee(
    "ram",
    # "Shyam", #Goes into skill cause something name takes only one argument
    "Python",
    "Django",
    "JS",
    age = 22,
    city = "KTM"
)

'''
simple thing to know * stores as tuples and ** stores a
s dictionary for simple understanding hehe'''