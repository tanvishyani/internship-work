# operators in python
# 1.arithmetic
print("/n====Arithmetic Operators====")
a = 20
b = 10

print("Addition:",a+b)
print("Subtraction:",a-b)
print("Multiplication:",a*b)
print("Division:",a/b)
print("Floor Division:",a//b)
print("Modulus:",a%b)
print("Exponentiation:",a**b)

# 2.assignment operators
print("/n====Assignment Operators====")

no = 10
print("Original no:",no)

no += 5
print("After += 5:",no)

no -= 3
print("After -= 3:",no)

no *= 2
print("After *= 2:",no)

no /= 4
print("After /= 4:",no)

# 3.comparison
print("/n====Comparison operators====")

x = 15
y = 10

print("Equal:",x==y)
print("Not Equal:",x!=y)
print("Greater Than:",x>y)
print("Less Than:",x>y)
print("Greater than or eual:",x>=y)
print("Less than or equal:",x<=y)

# 4.logical operators
print("/n====Logical====")

age = 21
has_id = True

print("AND:",age>=18 and has_id)
print("OR:",age>=18 or has_id)
print("NOT:",not has_id)

# 5.membership
print("/n====Membership====")

sub = ["python","javascript","SQL"]

print("Python in sub :","python" in sub)
print("Java in sub :","java" not in sub)

# 6.identify
print("/n====Identify====")

first = [10,20,30]
second = first
third = [10,20,30]

print("First in second:",first is second)
print("First in third:",first is third)
print("First == third:",first==third)

# 7.bitwise
print("/n====Bitwise====")

a=5
b=3

print("Bitwise AND:",a & b)
print("Bitwise OR:",a | b)
print("Bitwise XOR:",a ^ b)
print("Left shift:",a << 1)
print("Right shift:",a >> 1)
