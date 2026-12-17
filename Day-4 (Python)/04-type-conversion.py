# type conversion in python

# 1.int to float
print("/n====Int to Float====")

no = 100
converted_no = float(no)

print("Original:",no)
print("Converted no:",converted_no)
print("Type:",type(converted_no))

# 2.flota to int
print("/n====Float to Int====")

price = 99.75
converted_p = int(price)

print("Original value:",price)
print("Converted value:",converted_p)
print("Type:",type(converted_p))

# 3.int to string
print("/n====Int to String====")

age = 21
age_string = str(age)

print("Age:",age_string)
print("Type:",type(age_string))

# 4.string to int
print("/n====String to Int====")

marks = "85"
converted_m = int(marks)

print("Original marks:",marks)
print("Converted marks:",converted_m)
print("Type:",type(converted_m))

# 5.string to float
print("/n====String to Float====")

per = "78.9"
con_per = float(per)

print("Percentage:",con_per)
print("Type:",type(con_per))

# 6.int to booleam
print("/n====Int to Boolean====")

value = 1
con_val = bool(value)

print("Original:",value)
print("Converted Value:",con_val)
print("Type:",type(con_val))

# 7.user input
print("/n====user input conversion====")

user_age = input("Enter you age:")

con_age = int(user_age)

print("Your age:",con_age)
print("Age after 5 years:",con_age + 5)
