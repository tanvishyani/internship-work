# tuples in python
# 1.creating a tuple
print("\n====Creating a Tuple====")

stud = ("Tanvi","Mahi","Tirth","Selvi")
print("Students:",stud)

# 2.accessing tuple element
print("\n====Accessing elements====")

print("First student:",stud[0])
print("Second student:",stud[1])
print("Last student:",stud[-1])

# 3.tuple length
print("\n====Tuple Length====")

print("Total students:",len(stud))

# 4.tuple slicing
print("\n====Tuple Slicing====")

no = (10,20,30,40,50,60)

print("First three:",no[:3])
print("Last three:",no[-3:])
print("Middle :",no[2:5])

# 5.loop through a tuple
print("\n====Loop through tuple====")

for student in stud:
	print("Name:",student)

# 6.checking an element
print("\n====Checking an element====")

if "Tanvi" in stud:
	print("Tanvi is present in the tuple.")
else:
	print("Tanvi is not present in the tuple")

# 7.tuple methods
print("\n====Tuple Methods====")

marks = (85,75,80,90,65)
print("Marks:",marks)
print("Count of 85:",marks.count(85))
print("Index of 90:",marks.count(90))

# 8.tuple with different data types
print("\n====Different data types====")

student = ("Tanvi",21,85.5,True)
print("Student details:",student)

# 9.tuple packing and unpacking
print("\n====Packing and Unpacking====")

stud_detail = ("Mahi","Bsc IT",86)

name,course,per=stud_detail

print("Name:",name)
print("Course:",course)
print("Percentage:",per)

# 10.signle elemet tuple
print("\n====Single element tuple====")

single_stud = ("Tanvi",)

print("Singlr element tuple:",single_stud)
print("Data type:",type(single_stud))


# 11.converting list into tuple
print("\n====List to Tuple====")

sub = ["Python","Java","Database"]

sub_tuple = tuple(sub)

print("Original list:",sub)
print("Converted tuple:",sub_tuple)

# 12.user input
print("\n====User Input====")

stud_name = []

for i in range(3):
	name = input("Enter student name:")
	stud_name.append(name)
studs_tuple = tuple(stud_name)

print("Student tuple:",studs_tuple)
print("Total students:",len(studs_tuple))
