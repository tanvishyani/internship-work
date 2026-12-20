# 17 - File Handling in Python

# 1. Creating and Writing a File
print("\n==== Writing a File ====")

file = open("student.txt", "w")

file.write("Student Name: Tanvi\n")
file.write("Course: BSc IT\n")
file.write("College: LJ University\n")

file.close()

print("File created and data written successfully.")


# 2. Reading a File
print("\n==== Reading a File ====")

file = open("student.txt", "r")

content = file.read()

print(content)

file.close()


# 3. Appending Data to a File
print("\n==== Appending to a File ====")

file = open("student.txt", "a")

file.write("Marks: 85\n")

file.close()

print("New data added successfully.")


# 4. Reading Updated File
print("\n==== Updated File Content ====")

file = open("student.txt", "r")

print(file.read())

file.close()


# 5. Reading One Line
print("\n==== Reading One Line ====")

file = open("student.txt", "r")

print(file.readline())

file.close()


# 6. Reading All Lines
print("\n==== Reading All Lines ====")

file = open("student.txt", "r")

lines = file.readlines()

for line in lines:
    print(line.strip())

file.close()


# 7. Using With Statement
print("\n==== With Statement ====")

with open("student.txt", "r") as file:
    content = file.read()
    print(content)


# 8. Writing Multiple Lines
print("\n==== Writing Multiple Lines ====")

subjects = ["Python\n", "Java\n", "Database\n", "AI\n"]

with open("subjects.txt", "w") as file:
    file.writelines(subjects)

print("Subjects written successfully.")


# 9. Checking if File Exists
print("\n==== Checking File ====")

import os

if os.path.exists("student.txt"):
    print("Student file exists.")
else:
    print("Student file does not exist.")


# 10. File Information
print("\n==== File Information ====")

if os.path.exists("student.txt"):
    print("File Size:", os.path.getsize("student.txt"), "bytes")


# 11. User Input and File Writing
print("\n==== User Input ====")

name = input("Enter student name: ")
course = input("Enter course: ")

with open("student_details.txt", "w") as file:
    file.write("Student Name: " + name + "\n")
    file.write("Course: " + course + "\n")

print("Student details saved successfully.")


# 12. Reading User Details
print("\n==== Reading Student Details ====")

with open("student_details.txt", "r") as file:
    print(file.read())
