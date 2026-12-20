# 16 - Exception Handling in Python

# 1. Simple Try and Except
print("\n==== Try and Except ====")

try:
    number = int("abc")
    print("Number:", number)

except ValueError:
    print("Error: Invalid number.")


# 2. Handling Division by Zero
print("\n==== Division by Zero ====")

try:
    a = 10
    b = 0

    result = a / b

    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")


# 3. Using Else
print("\n==== Try Except Else ====")

try:
    number = int("100")

except ValueError:
    print("Invalid input.")

else:
    print("Conversion Successful:", number)


# 4. Using Finally
print("\n==== Finally Block ====")

try:
    print("Program is running.")

except Exception:
    print("An error occurred.")

finally:
    print("Finally block executed.")


# 5. Handling Multiple Exceptions
print("\n==== Multiple Exceptions ====")

try:
    number = int(input("Enter a number: "))
    result = 100 / number

    print("Result:", result)

except ValueError:
    print("Error: Please enter a valid number.")

except ZeroDivisionError:
    print("Error: Number cannot be zero.")


# 6. Using Raise Keyword
print("\n==== Raise Keyword ====")

age = 15

try:
    if age < 18:
        raise ValueError("Age must be 18 or above.")

    print("Eligible.")

except ValueError as error:
    print("Error:", error)


# 7. Exception Message
print("\n==== Exception Message ====")

try:
    marks = int("Python")

except ValueError as error:
    print("Error Message:", error)


# 8. Handling Index Error
print("\n==== Index Error ====")

students = ["Tanvi", "Mahi", "Tirth"]

try:
    print(students[5])

except IndexError:
    print("Error: Student index does not exist.")


# 9. Handling Key Error
print("\n==== Key Error ====")

student = {
    "name": "Tanvi",
    "course": "BSc IT"
}

try:
    print(student["age"])

except KeyError:
    print("Error: Key not found in dictionary.")


# 10. User Input with Exception Handling
print("\n==== User Input ====")

try:
    marks = int(input("Enter your marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100.")

    print("Your Marks:", marks)

except ValueError as error:
    print("Invalid Input:", error)

finally:
    print("Program completed.")
