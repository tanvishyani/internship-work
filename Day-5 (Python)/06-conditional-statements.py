# conditional satements
# 1.IF statement
print("/n====IF Statement====")

age = 21

if age >= 18:
	print("You are eligible to vote.")

# 2.IF-ELSE Statement
print("/n====IF-ELSE Statement====")

marks = 75

if marks >= 40:
	print("Student is pass.")
else:
	print("Student is fail.")

# 3.IF-ELIF-ELSE statement
print("/n====IF-ELIF-ELSE Statement====")

per = 85

if per >= 90:
	print("Grade : A")
elif per >= 80:
	print("Grade : B")
elif per >= 60:
	print("Grade : C")
else:
	print("Fail")

# 4.nested IF statemet
print("/n====Nested If statement====")

age = 21
has_id = True

if age >= 18:
	if has_id:
		print("You can enter.")
	else:
		print("ID is required.")
else:
	print("You are not eligible.")

# 5.multipke conditions
print("/n====Logical condition====")

attendance = 85
marks =70

if attendance >= 75 and marks >=40:
	print("Student is eligible.")
else:
	print("student is not eligible.")

# 6.user input
print("/n====User Input====")

mark = int(input("Enter marks:"))

if mark >= 90:
	print("Grade : A")
elif mark >= 70:
	print("Grade : B")
elif mark >= 50:
	print("Grade : C")
else:
	print("Fail")
