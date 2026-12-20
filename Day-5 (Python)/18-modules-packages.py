
# 1. Importing a complete module
print("==== Importing Modules ====")

import math

print("Square Root:", math.sqrt(25))
print("Power:", math.pow(2, 3))
print("Value of Pi:", math.pi)


# 2. Importing a specific function
print("\n==== From Import ====")

from math import factorial, ceil, floor

print("Factorial:", factorial(5))
print("Ceiling:", ceil(4.3))
print("Floor:", floor(4.8))


# 3. Using an alias
print("\n==== Module Alias ====")

import random as r

print("Random Number:", r.randint(1, 100))
print("Random Choice:", r.choice(["Python", "Java", "JavaScript"]))


# 4. Date and Time Module
print("\n==== Date and Time ====")

import datetime

today = datetime.date.today()
current_time = datetime.datetime.now()

print("Today's Date:", today)
print("Current Date and Time:", current_time)


# 5. Creating a List and Using a Module
print("\n==== Module with List ====")

numbers = [10, 20, 30, 40, 50]

print("Numbers:", numbers)
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Total:", sum(numbers))


# 6. Creating Your Own Module
print("\n==== Custom Module ====")

# We will import this module in the next section.
print("A custom module contains reusable Python code.")

