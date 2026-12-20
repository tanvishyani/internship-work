
# 1. Even or Odd
print("==== Even or Odd ====")

number = 10

if number % 2 == 0:
    print(number, "is Even")
else:
    print(number, "is Odd")


# 2. Prime Number
print("\n==== Prime Number ====")

number = 17
is_prime = True

if number <= 1:
    is_prime = False
else:
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break

if is_prime:
    print(number, "is a Prime Number")
else:
    print(number, "is not a Prime Number")


# 3. Palindrome
print("\n==== Palindrome ====")

word = "madam"

if word == word[::-1]:
    print(word, "is a Palindrome")
else:
    print(word, "is not a Palindrome")


# 4. Fibonacci Series
print("\n==== Fibonacci Series ====")

a = 0
b = 1

for i in range(10):
    print(a, end=" ")
    a, b = b, a + b


# 5. Factorial
print("\n\n==== Factorial ====")

number = 5
factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("Factorial of", number, "is:", factorial)


# 6. Reverse a Number
print("\n==== Reverse a Number ====")

number = 12345
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10

print("Reversed Number:", reverse)


# 7. Sum of Digits
print("\n==== Sum of Digits ====")

number = 1234
total = 0

while number > 0:
    digit = number % 10
    total += digit
    number //= 10

print("Sum of Digits:", total)


# 8. Armstrong Number
print("\n==== Armstrong Number ====")

number = 153
original = number
total = 0
digits = len(str(number))

while number > 0:
    digit = number % 10
    total += digit ** digits
    number //= 10

if total == original:
    print(original, "is an Armstrong Number")
else:
    print(original, "is not an Armstrong Number")


# 9. Find Largest Number
print("\n==== Largest Number ====")

numbers = [25, 80, 45, 90, 60]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest Number:", largest)


# 10. Count Vowels
print("\n==== Count Vowels ====")

text = "Python Programming"
vowels = "aeiouAEIOU"
count = 0

for char in text:
    if char in vowels:
        count += 1

print("Text:", text)
print("Total Vowels:", count)

