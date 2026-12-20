
# 1. Creating a Class and Object
print("==== Class and Object ====")

class Student:
    def display(self):
        print("Student Name: Tanvi")
        print("Course: BSc IT")

student1 = Student()
student1.display()


# 2. Constructor (__init__)
print("\n==== Constructor ====")

class StudentDetails:
    def __init__(self, name, course):
        self.name = name
        self.course = course

    def show_details(self):
        print("Name:", self.name)
        print("Course:", self.course)

student2 = StudentDetails("Tanvi", "BSc IT")
student2.show_details()


# 3. Instance Variables and Methods
print("\n==== Instance Variables ====")

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee:", self.name)
        print("Salary:", self.salary)

emp1 = Employee("Mahi", 25000)
emp1.display()


# 4. Inheritance
print("\n==== Inheritance ====")

class Person:
    def introduce(self):
        print("I am a person.")

class Teacher(Person):
    def teach(self):
        print("I teach students.")

teacher1 = Teacher()
teacher1.introduce()
teacher1.teach()


# 5. Encapsulation
print("\n==== Encapsulation ====")

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def show_balance(self):
        print("Account Balance:", self.__balance)

account = BankAccount(5000)
account.show_balance()


# 6. Polymorphism
print("\n==== Polymorphism ====")

class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

animals = [Dog(), Cat()]

for animal in animals:
    animal.sound()


# 7. Method Overriding and super()
print("\n==== Method Overriding ====")

class Parent:
    def show(self):
        print("This is the parent class.")

class Child(Parent):
    def show(self):
        super().show()
        print("This is the child class.")

child1 = Child()
child1.show()

