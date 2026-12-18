# strings in python
# 1.string creation
print("\n====string Creation====")

name = "Mahi"
course = 'Bsc It'

print("Name:",name)
print("Course:",course)

# 2.string length
print("\n====String Length====")

clg = "LJ University"

print("College:",clg)
print("Length:",len(clg))

# 3.accessing characters
print("\n====Accessing Characters====")

name = "Tirth"

print("First char :",name[0])
print("Second char :",name[1])
print("last char :",name[-1])

# 4.uppercase and lowercase
print("\n====Uppercase and Lowercase====")

text = "python programming"

print("Uppercase:",text.upper())
print("Lowercase:",text.lower())

# 5.string slicing
print("\n====String Slicing====")

lang = "Python"

print("first four char:",lang[0:4])
print("between char:",lang[1:3])
print("last four char:",lang[-4:])

# 6.removing extra space
print("\n====Strip method====")

msg = "  welcome to python  "

print("Original:",msg)
print("After Strip:",msg.strip())

# 7.replace method
print("\n====Replace method====")
 
sen = "I am learning java"

new_sen = sen.replace("java","python")

print("Original:",sen)
print("Updated:",new_sen)

# 8.find method
print("\n====Find Method====")

text = "Python is easy to learn"

print("Position of easy:",text.find("easy"))
print("Position of learn:",text.find("learn"))

# 9.split and join methods
print("\n====Split and Join====")

sub = "python,java,dababase,AI"

sub_list = sub.split(",")
print("Subject list:",sub_list)

join_sub = "-".join(sub_list)
print("Join sub:",join_sub)

# 10.string formatting
print("\n====String Formatting====")

stud_name = "Selvi"
marks = 85

print(f"{stud_name} scored {marks} marks.")

# 11.checking string content
print("\n====String Checking====")

course = "Python"

print("Starts with py:",course.startswith("Py"))
print("Ends with on:",course.endswith("on"))
print("Is aplhabetic:",course.isalpha())

# 12.user input
print("\n====User Input====")

user_name=input("Enter your name:")

print("Welcome,",user_name)
print("Your name has,",len(user_name),"Characters.")
print("Uppercase name:",user_name.upper())
