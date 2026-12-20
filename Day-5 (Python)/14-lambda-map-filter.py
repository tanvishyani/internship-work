# 14 - Lambda Functions, map() and filter() in Python

# 1. Simple Lambda Function
print("\n==== Simple Lambda Function ====")

square = lambda number: number * number

print("Square:", square(5))


# 2. Lambda with Two Arguments
print("\n==== Lambda with Two Arguments ====")

add = lambda a, b: a + b

print("Addition:", add(10, 20))


# 3. Lambda for Multiplication
print("\n==== Lambda Multiplication ====")

multiply = lambda a, b: a * b

print("Multiplication:", multiply(5, 4))


# 4. Lambda with Conditions
print("\n==== Lambda with Conditions ====")

check_result = lambda marks: "Pass" if marks >= 40 else "Fail"

print("Result:", check_result(85))
print("Result:", check_result(30))


# 5. Using map() with a List
print("\n==== Map Function ====")

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x * x, numbers))

print("Original Numbers:", numbers)
print("Squares:", squares)


# 6. Using map() to Convert Values
print("\n==== Map with Multiplication ====")

numbers = [10, 20, 30, 40]

doubled = list(map(lambda x: x * 2, numbers))

print("Original Numbers:", numbers)
print("Doubled Numbers:", doubled)


# 7. Using filter() with a List
print("\n==== Filter Function ====")

numbers = [10, 15, 20, 25, 30, 35]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("Original Numbers:", numbers)
print("Even Numbers:", even_numbers)


# 8. Filtering Passing Students
print("\n==== Filter Student Marks ====")

marks = [85, 35, 90, 25, 75, 60]

passed_students = list(filter(lambda x: x >= 40, marks))

print("All Marks:", marks)
print("Passing Marks:", passed_students)


# 9. Using map() with Strings
print("\n==== Map with Strings ====")

names = ["tanvi", "mahi", "tirth"]

uppercase_names = list(map(lambda name: name.upper(), names))

print("Original Names:", names)
print("Uppercase Names:", uppercase_names)


# 10. Using map() and filter() Together
print("\n==== Map and Filter Together ====")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

squares = list(map(lambda x: x * x, even_numbers))

print("Original Numbers:", numbers)
print("Even Numbers:", even_numbers)
print("Squares of Even Numbers:", squares)


# 11. Sorting with Lambda
print("\n==== Sorting with Lambda ====")

students = [
    ("Tanvi", 85),
    ("Mahi", 90),
    ("Tirth", 75)
]

students.sort(key=lambda student: student[1])

print("Students Sorted by Marks:", students)


# 12. User Input with Lambda
print("\n==== User Input ====")

number = int(input("Enter a number: "))

square = lambda x: x * x

print("Square of", number, "is", square(number))# lambda function,map() and filter() in python

