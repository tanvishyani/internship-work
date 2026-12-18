# functions in python
# 1.simple function
print("\n====Simple Function====")

def greet():
	print("Welcome to ython programming.")

greet()

# 2.function with parameters
print("\n====Functions with parameter====")

def stud_info(name,course):
	print("Student name:",name)
	print("Course:",course)

stud_info("Tanvi","Bsc IT")

# 3.functions with return value
print("\n====Function with return value====")

def add(a,b):
	return a+b

result = add(10,20)
print("Addition:",result)

# 4.function with multiple parameter
print("\n====Multiple Parameter====")

def total_cal(marks1,marks2,marks3):
	total = marks1+marks2+marks3
	return total

total_mark = total_cal(85,90,75)
print("Total marks:",total_mark)

# 5.default argument
print("\n====Default Argument====")

def welcome(name,course="Bsc IT"):
	print("Welcome:",name)
	print("Course:",course)

welcome("Tanvi")
welcome("Mahi","BCA")

# 6.keyword argument
print("\n====Keyword Argument====")

def display(name,age,city):
	print("Name:",name)
	print("Age:",age)
	print("City:",city)

display(name="Mahi",age=21,city="Ahmedabad")

# 7.arbitrary argument (*args)
print("\n====Arbitrary Argument====")

def add_no(*numbers):
	total=sum(numbers)
	print("Total:",total)

add_no(10,20,30)
add_no(5,10,15,30)

# 8.keyword arbitrary argument (**kwargs)
print("\n====Keyword arbitrary argument====")

def stud_detail(**details):
	for key,value in details.items():
		print(key,":",value)

stud_detail(name="Tirth",course="Bsc IT",marks=85)

# 9.function with conditions
print("\n====Function with conditions====")

def check_result(marks):
	if marks >= 40:
		return "Pass"
	else:
		return "Fail"

print("Result:",check_result(85))
print("Result:",check_result(30))

# 10.lamda function introduction
print("\n====Lambda Function====")

square = lambda no:no*no
print("Square:",square(5))

# 11.function calling another function
print("\n====Function Calling====")

def cal_square(no):
	return no*no

def display_result(no):
	result = cal_square(no)
	print("Square of",no,"is",result)

display_result(6)

# 12.user input with function
print("\n====User Input====")

def cal_per(mark1,mark2,mark3):
	total = mark1+mark2+mark3
	per = total/3
	return per

mark1=int(input("Enter first subject marks:"))
mark2=int(input("enter second subject marks:"))
mark3=int(input("Enter third subject marks:"))

per = cal_per(mark1,mark2,mark2)

print("Percentage:",per)
