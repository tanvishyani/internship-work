# sets in python
# 1.creating set
print("\n====Creating set====")

stud = {"Tanvi","Mahi","Tirth","Selvi"}
print("Students:",stud)

# 2.duplicate value in set
print("\n====Duplicate Value====")

no = {10,20,30,40,20,50}
print("Numbers:",no)

# 3.adding elements
print("\n====Adding Elements====")
stud.add("Rudra")
 
print("After add:",stud)

# 4.adding multiple elements
print("\n====Adding multiple elements====")

stud.update(["priya","rahul"])
print("After update:",stud)

# 5.removing elements
print("\n====Removing Elements====")

stud.remove("Mahi")
print("After remove:",stud)

stud.discard("Selvi")
print("After discard:",stud)

# 6.set length
print("\n====Set Length====")

print("Total students:",len(stud))

# 7.checking an element
print("\n====Checking an element====")

if "Tirth" in stud:
	print("Tirth is present in the set.")
else:
	print("Tirth is not present in the set.")

# 8.union of sets
print("\n====Union====")

python_stud = {"Tanvi","Mahi","Tirth"}
java_stud = {"Mahi","Riya","Rudra"}

print("Python students:",python_stud)
print("Java students:",java_stud)

print("Union:",python_stud.union(java_stud))

# 9.intersection of sets
print("\n====Intersection====")
print("Common students:",python_stud.intersection(java_stud))

# 10.difference of sets
print("\n====Difference====")
print("Only python students:",python_stud.difference(java_stud))

# 11.loop through a set
print("\n====Loop through set====")

for student in python_stud:
	print("Student name:",student)

# 12.set operations
print("\n====Set Opeartion====")

set_a = {1,2,3,4}
set_b = {3,4,5,6}

print("Set A:",set_a)
print("Set B:",set_b)

print("Union:",set_a | set_b)
print("Intersection:",set_a & set_b)
print("Diffrence:",set_a - set_b)

# 13.user input
print("\n====User input====")

sub = set()

for i in range(3):
	subject = input("Enter sub name:")
	sub.add(subject)

print("subject set",sub)
print("Total unique sub:",len(sub))
