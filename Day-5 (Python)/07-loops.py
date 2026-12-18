# loops in python
# 1.For loop
print("\n====For Loop====")

for i in range(1,6):
	print("Number:",i)

# 2.while loop
print("\n====While Loop====")

count = 1

while count <= 5:
	print("Count:",count)
	count += 1

# 3.rage function
print("\n====Range function====")

for i in range(2,11,2):
	print("even number:",i)

# 4.break statement
print("\n====Break satement====")

for i in range(1,6):
	if i==4:
		break
	print(i)

# 5.continue statement
print("\n====Continue Statement====")

for i in range(1,6):
	if i==3:
		continue
	print(i)

# 6.loop through string
print("\n====Loop through string====")

name = "Python"

for character in name:
	print(character)

# 7.loop through a list
print("\n====Loop Throgh list====")

student = ["Tanvi","Mahi","Tirth"]

for stud in student:
	print("Student name:",stud)

# 8.nested loop
print("\n====Nested Loop====")

for i in range(1,4):
	for j in range(1,4):
		print(i,j)

# 9. multiplication table
print("\n====Multiplication Table====")

no = 5

for i in range(1,11):
	print(no,"X",i,"=",no*i)

# 10.user input
print("\n====User Input====")
number = int(input("Enter no:"))
count = 1
while count <= 10:
	print(number,"X",count,"=",number*count)
	count += 1
