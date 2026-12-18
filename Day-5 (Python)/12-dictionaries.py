# dictionaries in python
# 1.creating a dictionary
print("\n====Creating a dictionary====")

stud = {
	"name":"Tanvi",
	"course":"Bsc IT",
	"age":21,
	"marks":85
}
print("Student details:",stud)

# 2.accessing dictionary value
print("\n====Accessing values====")

print("Name:",stud["name"])
print("Course:",stud["course"])
print("Marks:",stud["marks"])

# 3.using get() method
print("\n====Get method====")

print("Age:",stud.get("age"))
print("City:",stud.get("city","not available"))

# 4.updating dictionary value
print("\n====Updating Value====")

stud["marks"]=90
stud["city"]="Ahmedabad"

print("Updated student:",stud)

# 5.adding new elements
print("\n====Adding Elements====")

stud["email"]="mahi@example.com"
print("After adding:",stud)

# 6.removing elements
print("\n====Removing elements====")

stud.pop("age")
print("After pop:",stud)
stud.popitem()

print("After popitem:",stud)

# 7.dict key and value
print("\n====Keys and values====")

print("Keys:",stud.keys())
print("Values:",stud.values())
print("Items:",stud.items())

# 8.loop through a dict
print("\n====Loop through dict====")

for key,value in stud.items():
	print(key,":",value)

# 9.checking a key
print("\n====Checking a key====")

if "name" in stud:
	print("Student name is available.")
else:
	print("Student name is not avaialable.")

# 10.dict len
print("\n====Dictionary length====")
print("Total elements:",len(stud))

# 11.nested dict
print("\n====Nested dictionary====")

student = {
	"stud1":{
		"name":"Mahi",
		"age":21
	},
	"stud2":{
		"name":"selvi",
		"age":23
	}
}
print("First student:",student["stud1"]["name"])
print("Second student:",student["stud2"]["name"])

# 12.user input
print("\n====User input====")

stud_name = input("Enter student name:")
course = input("Enter course:")
marks = int(input("Enter marks:"))

student_details = {
	"name":stud_name,
	"course":course,
	"marks":marks
}
print("\nstudent info:")

for key,value in student_details.items():
	print(key.capitalize(),":",value)

