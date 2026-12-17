# variables in python
# 1.creating variables
print("\n====creating variable====")

name = "Tanvi"
age = 21
course = "Bsc IT"
semester = 6

print("Name:",name)
print("Age:",age)
print("Course:",course)
print("Semester:",semester)

# 2.Updating variables
print("\n====updating variables====")

marks = 85
print("Original marks:",marks)

marks = 95
print("Updated marks:",marks)

# 3.multiple variable assignmnet
print("\n====multiple variable assignment====")

student1,student2,student3 = "Tanvi","Mahi","Tirth"

print("Student 1:",student1)
print("Student 2:",student2)
print("Student 3:",student3)

# 4.assigning same value
print("/n====assigning same value====")
x=y=z = 100
print("X:",x)
print("Y:",y)
print("Z:",z)

# 5.variable data types
print("/n====variable data types====")

name = "Tanvi"
marks = 85
per = 85.5
is_passed = True

print("Name:",type(name))
print("Marks:",type(marks))
print("Percentage:",type(per))
print("Passed:",type(is_passed))

# 6.user input
print("/n====user input====")

student_name = input("Enter your name:")
student_age = int(input("Enter your age:"))

print("Student namr:",student_name)
print("Student age:",student_age)
