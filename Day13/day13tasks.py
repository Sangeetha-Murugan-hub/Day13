# ==============================================================
# TASK 1: Class and Object
# ==============================================================

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_details(self):
        print(f"Car Details → Brand: {self.brand}, Model: {self.model}, Year: {self.year}")


car1 = Car("Toyota", "Corolla", 2022)
print("\n--- TASK 1 OUTPUT ---")
car1.display_details()


# ==============================================================
# TASK 2: Add Methods to a Class
# ==============================================================

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def start_engine(self):
        print(f"Engine started! {self.brand} {self.model} is ready to go.")


car2 = Car("Tesla", "Model 3", 2023)
print("\n--- TASK 2 OUTPUT ---")
car2.start_engine()


# ==============================================================
# TASK 3: Constructor (__init__) - Multiple Objects
# ==============================================================

car3 = Car("BMW", "X5", 2024)
car4 = Car("Honda", "City", 2021)

print("\n--- TASK 3 OUTPUT ---")
car3.start_engine()
car4.start_engine()


# ==============================================================
# TASK 4: Encapsulation (Private Variables)
# ==============================================================

class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance  # private attribute

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited ₹{amount}")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrew ₹{amount}")
        else:
            print("Insufficient funds!")

    def check_balance(self):
        print(f"Current Balance: ₹{self.__balance}")


print("\n--- TASK 4 OUTPUT ---")
account = BankAccount(1000)
account.deposit(500)
account.withdraw(200)
account.check_balance()


# ==============================================================
# TASK 5: Inheritance (Parent & Child Classes)
# ==============================================================

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def show_details(self):
        print(f"Vehicle: {self.brand} {self.model}")


class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats


print("\n--- TASK 5 OUTPUT ---")
car5 = Car("Hyundai", "i20", 5)
car5.show_details()


# ==============================================================
# TASK 6: Method Overriding (Polymorphism)
# ==============================================================

class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats

    def show_details(self):
        print(f"Car: {self.brand} {self.model}, Seats: {self.seats}")


print("\n--- TASK 6 OUTPUT ---")
car6 = Car("Kia", "Seltos", 5)
car6.show_details()


# ==============================================================
# TASK 7: Multiple Inheritance
# ==============================================================

class Teacher:
    def work(self):
        print("Teaching students...")


class Researcher:
    def work(self):
        print("Conducting research...")


class Professor(Teacher, Researcher):
    def guide(self):
        print("Guiding students and managing research.")


print("\n--- TASK 7 OUTPUT ---")
prof = Professor()
prof.work()  # From Teacher (Method Resolution Order)
prof.guide()


# ==============================================================
# TASK 8: Abstract Class & Method
# ==============================================================

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


print("\n--- TASK 8 OUTPUT ---")
circle = Circle(5)
rectangle = Rectangle(4, 6)
print("Circle Area:", circle.area())
print("Rectangle Area:", rectangle.area())


# ==============================================================
# TASK 9: Operator Overloading
# ==============================================================

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def display(self):
        print(f"Vector({self.x}, {self.y})")


print("\n--- TASK 9 OUTPUT ---")
v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2
v3.display()


# ==============================================================
# TASK 10: Class Method & Static Method
# ==============================================================

class Person:
    count = 0

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Person.count += 1

    @classmethod
    def count_people(cls):
        print(f"Total Persons Created: {cls.count}")

    @staticmethod
    def is_adult(age):
        return age >= 18


print("\n--- TASK 10 OUTPUT ---")
p1 = Person("Arun", 25)
p2 = Person("Arthi", 17)
Person.count_people()
print("Is Arthi an adult?", Person.is_adult(p2.age))



import os

# ==============================================================
# ✅ TASK 11: File Handling with OOP (Fixed)
# ==============================================================

class BankAccountFile:
    def __init__(self, balance=0):
        self.__balance = balance
        # Create a safe path for the transactions file
        self.file_path = os.path.join(os.getcwd(), "transactions.txt")

    def deposit(self, amount):
        self.__balance += amount
        self.save_transaction(f"Deposited ₹{amount}")

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            self.save_transaction(f"Withdrew ₹{amount}")
        else:
            self.save_transaction("Failed withdrawal - Insufficient funds")

    def save_transaction(self, message):
        try:
            with open(self.file_path, "a", encoding="utf-8") as file:
                file.write(message + "\n")
        except Exception as e:
            print(f"⚠️ Error saving transaction: {e}")

    def read_transactions(self):
        print("\nTransaction History:")
        try:
            if os.path.exists(self.file_path):
                with open(self.file_path, "r", encoding="utf-8") as file:
                    print(file.read())
            else:
                print("No transactions found.")
        except Exception as e:
            print(f"⚠️ Error reading file: {e}")


print("\n--- TASK 11 OUTPUT ---")
account_file = BankAccountFile(2000)
account_file.deposit(1000)
account_file.withdraw(500)
account_file.read_transactions()


# ==============================================================
# ✅ TASK 12: Mini Project - Student Management System
# ==============================================================

class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def update_marks(self, new_marks):
        self.marks = new_marks

    def display(self):
        print(f"Name: {self.name}, Age: {self.age}, Marks: {self.marks}")


print("\n--- TASK 12 OUTPUT ---")
students = [
    Student("Vasunitha", 20, 85),
    Student("Kia", 19, 90)
]

students[0].update_marks(88)

for s in students:
    s.display()


# ==============================================================
# ✅ TASK 13: Mini Project - Employee Payroll System (Fixed)
# ==============================================================

class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary
        self.file_path = os.path.join(os.getcwd(), "employees.txt")

    def calculate_salary_after_tax(self):
        tax = 0.1 * self.salary
        net_salary = self.salary - tax
        print(f"{self.name}'s Salary after Tax: ₹{net_salary}")
        return net_salary

    def give_raise(self, percent):
        self.salary += self.salary * (percent / 100)
        print(f"{self.name} got a raise of {percent}%. New Salary: ₹{self.salary}")

    def save_to_file(self):
        try:
            with open(self.file_path, "a", encoding="utf-8") as file:
                file.write(f"{self.name}, {self.emp_id}, ₹{self.salary}\n")
        except Exception as e:
            print(f"⚠️ Error saving employee record: {e}")

    def display(self):
        print(f"Name: {self.name}, ID: {self.emp_id}, Salary: ₹{self.salary}")


print("\n--- TASK 13 OUTPUT ---")
emp1 = Employee("Sandra", "E101", 50000)
emp2 = Employee("Leela", "E102", 60000)

emp1.give_raise(10)
emp2.calculate_salary_after_tax()

emp1.save_to_file()
emp2.save_to_file()

emp1.display()
emp2.display()
