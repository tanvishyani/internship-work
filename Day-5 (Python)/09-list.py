# list in python
# 1.creating list
print("\n====Creating a list====")

stud = ["Tanvi","Mahi","Tirth","Selvi"]
print("Students:",stud)

# 2.accessing list elements
print("\n====Accessing Elements====")

print("First student:",stud[0])
print("Second student:",stud[1])
print("Last student:",stud[-1])

# 3.updating list elements
print("\n====Updating Elements====")

stud[1]="Devu"

print("Updated Students:",stud)

# 4.adding elements
print("\n====Adding elements====")

stud.append("Dhruvi")
print("After append:",stud)

stud.insert(1,"Rudra")
print("After Insert:",stud)

# 5.removing elemenys
print("\n====Removing Elements====")

stud.remove("Tanvi")
print("After remove:",stud)

removed_stud = stud.pop()
print("Removed student:",removed_stud)
print("After pop:",stud)

# 6.list length
print("\n====List Length====")

print("Total students:",len(stud))

# 7.sorting a list
print("\n====Sorting a list====")

marks = [85,65,90,70,80]

marks.sort()
print("Ascending order:",marks)

marks.sort(reverse=True)
print("Dedcending order:",marks)

# 8.loop through a list
print("\n====Loop through list====")

for student in stud:
	print("Student name:",student)

# 9.checking an element
print("\n====Checking an element====")

if "Tirth" in stud:
	print("Tirth is present in the list.")
else:
	print("Tirth is not present in the list.")

# 10.list slicing
print("\n====List Slicing====")

no = [10,20,30,40,50,60,70,80,90]
print("First three:",no[:3])
print("Last three:",no[-3:])
print("Middle elements:",no[2:5])

# 11.copying a list
print("\n====Copying a list====")

og_list = ["python","java","SQL"]
copied_list = og_list.copy()

print("Original list:",og_list)
print("Copied list:",copied_list)

# 12.user input
print("\n====user Input====")

stud_name = []

for i in range(3):
	name = input("Enter name:")
	stud_name.append(name)

print("Student list:",stud_name)
print("Total students:",len(stud_name))
