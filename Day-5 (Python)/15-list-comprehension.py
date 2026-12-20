# 15 - List Comprehension in Python

# 1. Basic List Comprehension
print("\n==== Basic List Comprehension ====")

numbers = [1, 2, 3, 4, 5]

squares = [x * x for x in numbers]

print("Numbers:", numbers)
print("Squares:", squares)


# 2. Creating a List of Even Numbers
print("\n==== Even Numbers ====")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = [x for x in numbers if x % 2 == 0]

print("Even Numbers:", even_numbers)


# 3. Creating a List of Odd Numbers
print("\n==== Odd Numbers ====")

odd_numbers = [x for x in numbers if x % 2 != 0]

print("Odd Numbers:", odd_numbers)


# 4. List Comprehension with Strings
print("\n==== String List Comprehension ====")

names = ["tanvi", "mahi", "tirth"]

uppercase_names = [name.upper() for name in names]

print("Original Names:", names)
print("Uppercase Names:", uppercase_names)


# 5. List Comprehension with Conditions
print("\n==== Conditional List Comprehension ====")

marks = [85, 35, 90, 25, 75, 60]

passed_marks = [mark for mark in marks if mark >= 40]

print("All Marks:", marks)
print("Passing Marks:", passed_marks)


# 6. If-Else in List Comprehension
print("\n==== If-Else List Comprehension ====")

results = ["Pass" if mark >= 40 else "Fail" for mark in marks]

print("Student Results:", results)


# 7. Converting Celsius to Fahrenheit
print("\n==== Temperature Conversion ====")

celsius = [0, 10, 20, 30, 40]

fahrenheit = [(temp * 9/5) + 32 for temp in celsius]

print("Celsius:", celsius)
print("Fahrenheit:", fahrenheit)


# 8. Extracting First Letters
print("\n==== Extracting First Letters ====")

subjects = ["Python", "Java", "Database", "AI"]

first_letters = [subject[0] for subject in subjects]

print("Subjects:", subjects)
print("First Letters:", first_letters)


# 9. Nested List Comprehension
print("\n==== Nested List Comprehension ====")

matrix = [[1, 2], [3, 4], [5, 6]]

flattened_list = [number for row in matrix for number in row]

print("Original Matrix:", matrix)
print("Flattened List:", flattened_list)


# 10. Removing Duplicate Values
print("\n==== Removing Duplicates ====")

numbers = [10, 20, 10, 30, 20, 40]

unique_numbers = list(dict.fromkeys(numbers))

print("Original List:", numbers)
print("Unique Numbers:", unique_numbers)


# 11. List Comprehension with range()
print("\n==== Range List Comprehension ====")

multiples = [x * 5 for x in range(1, 11)]

print("Multiples of 5:", multiples)


# 12. User Input
print("\n==== User Input ====")

user_numbers = []

for i in range(5):
    number = int(input("Enter a number: "))
    user_numbers.append(number)

squares = [x * x for x in user_numbers]

print("Entered Numbers:", user_numbers)
print("Squares:", squares)
