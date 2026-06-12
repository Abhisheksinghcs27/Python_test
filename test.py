"""
Python Assignment: OOP, Exception Handling, File Handling, Collections
Total: 30 Marks
"""

import os
from abc import ABC, abstractmethod

print("=" * 70)
print("SECTION 1: OOP (10 Marks)")
print("=" * 70)

# ============================================================================
# Q1: Employee Class with Private Salary Variable (3 Marks)
# ============================================================================
print("\n[Q1] Employee Class with Private Salary")
print("-" * 70)

class Employee:
    """Employee class with private salary variable"""
    
    def __init__(self, name, salary=50000):
        self.name = name
        self.__salary = salary
    
    def increment(self):
        """Increment salary by 10000"""
        self.__salary += 10000
        print(f"{self.name}: Salary incremented by 10000. New salary: {self.__salary}")
    
    def deduct(self):
        """Deduct salary by 5000"""
        self.__salary -= 5000
        print(f"{self.name}: Salary deducted by 5000. New salary: {self.__salary}")
    
    def get_salary(self):
        """Get and print current salary"""
        print(f"{self.name}: Current Salary = {self.__salary}")
        return self.__salary


# Create 2 Employee objects and call all methods
emp1 = Employee("John")
emp2 = Employee("Sarah")

print("\nEmployee 1 - John:")
emp1.get_salary()
emp1.increment()
emp1.deduct()
emp1.get_salary()

print("\nEmployee 2 - Sarah:")
emp2.get_salary()
emp2.increment()
emp2.increment()
emp2.deduct()
emp2.get_salary()


# ============================================================================
# Q2: Abstract Vehicle Class with Child Classes (4 Marks)
# ============================================================================
print("\n\n[Q2] Abstract Vehicle Class with 3 Child Classes")
print("-" * 70)

class Vehicle(ABC):
    """Abstract class for vehicles"""
    
    @abstractmethod
    def start(self):
        """Abstract method to start vehicle"""
        pass
    
    @abstractmethod
    def stop(self):
        """Abstract method to stop vehicle"""
        pass
    
    @abstractmethod
    def fuel_type(self):
        """Abstract method to return fuel type"""
        pass


class Car(Vehicle):
    """Car class inheriting from Vehicle"""
    
    def start(self):
        return "Car started"
    
    def stop(self):
        return "Car stopped"
    
    def fuel_type(self):
        return "Petrol"


class Bike(Vehicle):
    """Bike class inheriting from Vehicle"""
    
    def start(self):
        return "Bike started"
    
    def stop(self):
        return "Bike stopped"
    
    def fuel_type(self):
        return "Petrol"


class Tesla(Vehicle):
    """Tesla class inheriting from Vehicle"""
    
    def start(self):
        return "Tesla started"
    
    def stop(self):
        return "Tesla stopped"
    
    def fuel_type(self):
        return "Electric"


# Create objects and call all methods
car = Car()
print(f"Car: {car.start()}")
print(f"Car Fuel Type: {car.fuel_type()}")
print(f"Car: {car.stop()}")

bike = Bike()
print(f"\nBike: {bike.start()}")
print(f"Bike Fuel Type: {bike.fuel_type()}")
print(f"Bike: {bike.stop()}")

tesla = Tesla()
print(f"\nTesla: {tesla.start()}")
print(f"Tesla Fuel Type: {tesla.fuel_type()}")
print(f"Tesla: {tesla.stop()}")


# ============================================================================
# Q3: Hybrid Inheritance (3 Marks)
# ============================================================================
print("\n\n[Q3] Hybrid Inheritance Program")
print("-" * 70)

class Father:
    """Father class with property and business methods"""
    
    def property(self):
        return "Father's Property: 10 acres of land"
    
    def business(self):
        return "Father's Business: Trading Company"


class Son(Father):
    """Son class inheriting from Father"""
    
    def study(self):
        return "Son: Studying Engineering"


class Daughter(Father):
    """Daughter class inheriting from Father"""
    
    def dance(self):
        return "Daughter: Dancing Classical Bharatanatyam"


class GrandChild(Son, Daughter):
    """GrandChild class with multiple inheritance from Son and Daughter"""
    
    def gaming(self):
        return "GrandChild: Playing Video Games"


# Create object of GrandChild and call ALL methods
grandchild = GrandChild()
print(f"{grandchild.property()}")
print(f"{grandchild.business()}")
print(f"{grandchild.study()}")
print(f"{grandchild.dance()}")
print(f"{grandchild.gaming()}")


print("\n" + "=" * 70)
print("SECTION 2: EXCEPTION HANDLING (8 Marks)")
print("=" * 70)

# ============================================================================
# Q4: Custom Exceptions and AgeVerification (4 Marks)
# ============================================================================
print("\n[Q4] Age Verification with Custom Exceptions")
print("-" * 70)

class UnderAgeError(Exception):
    """Custom exception for age less than 18"""
    pass


class InvalidAgeError(Exception):
    """Custom exception for age greater than 100"""
    pass


class AgeVerification:
    """Class to verify age with custom exceptions"""
    
    def set_age(self, age):
        """Set and validate age"""
        try:
            if age < 0:
                raise ValueError("Age cannot be negative!")
            elif age < 18:
                raise UnderAgeError(f"Age {age}: You are underage (less than 18)")
            elif age > 100:
                raise InvalidAgeError(f"Age {age}: Invalid age (greater than 100)")
            else:
                print(f"✓ Valid age! Age {age} is acceptable.")
        except ValueError as e:
            print(f"❌ ValueError: {e}")
        except UnderAgeError as e:
            print(f"❌ UnderAgeError: {e}")
        except InvalidAgeError as e:
            print(f"❌ InvalidAgeError: {e}")
        finally:
            print(f"Age verification process completed.\n")


# Test AgeVerification
av = AgeVerification()
print("Test 1: Negative age")
av.set_age(-5)

print("Test 2: Underage (16)")
av.set_age(16)

print("Test 3: Valid age (25)")
av.set_age(25)

print("Test 4: Invalid age (120)")
av.set_age(120)


# ============================================================================
# Q5: Login System with Custom Exception (4 Marks)
# ============================================================================
print("\n[Q5] Login System with Custom Exception")
print("-" * 70)

class AccountLockedError(Exception):
    """Custom exception for locked account"""
    pass


class LoginSystem:
    """Login system with attempt tracking"""
    
    def __init__(self):
        self.__password = 'python@123'
        self.__attempts = 3
    
    def login(self, password):
        """Login with password validation"""
        try:
            if password == self.__password:
                print("✓ Login successful!")
            else:
                self.__attempts -= 1
                if self.__attempts == 0:
                    raise AccountLockedError("Account locked! Too many failed attempts.")
                else:
                    print(f"❌ Incorrect password. Remaining attempts: {self.__attempts}")
        except AccountLockedError as e:
            print(f"❌ {e}")
        finally:
            print(f"Login attempt completed.\n")
    
    def reset_attempts(self):
        """Reset login attempts"""
        self.__attempts = 3
        print("✓ Attempts reset to 3\n")


# Test LoginSystem
ls = LoginSystem()
print("Test 1: Wrong password")
ls.login("wrong123")

print("Test 2: Wrong password again")
ls.login("bad123")

print("Test 3: Wrong password - Account locked")
ls.login("incorrect")

ls.reset_attempts()
print("Test 4: Correct password")
ls.login("python@123")


print("\n" + "=" * 70)
print("SECTION 3: FILE HANDLING (6 Marks)")
print("=" * 70)

# ============================================================================
# Q6: Student Report System (3 Marks)
# ============================================================================
print("\n[Q6] Student Report System")
print("-" * 70)

try:
    # Create report.txt with student data
    report_file = "report.txt"
    students_data = "Rahul-85\nPriya-90\nRohan-78\nSneha-92\nAmit-65\n"
    
    with open(report_file, 'w') as f:
        f.write(students_data)
    print(f"✓ Created {report_file} with student data")
    
    # Read file and print students with marks > 80
    print("\nStudents with marks > 80:")
    with open(report_file, 'r') as f:
        for line in f:
            name, marks = line.strip().split('-')
            marks = int(marks)
            if marks > 80:
                print(f"  {name}: {marks}")
except FileNotFoundError:
    print(f"❌ Error: {report_file} not found!")
finally:
    print("File reading process completed.\n")


# ============================================================================
# Q7: Employee File System (3 Marks)
# ============================================================================
print("\n[Q7] Employee File System")
print("-" * 70)

emp_file = "employees.txt"

# Create employees.txt with initial employees
initial_employees = "John Smith - IT\nRachel Green - HR\nMichael Scott - Management\n"
with open(emp_file, 'w') as f:
    f.write(initial_employees)
print(f"✓ Created {emp_file} with 3 employees")

# Read and print the file
print("\nInitial Employees:")
with open(emp_file, 'r') as f:
    print(f.read())

# Append 2 more employees
print("✓ Appending 2 more employees...")
with open(emp_file, 'a') as f:
    f.write("Derek Zoolander - Executive\nHansel McDonald - Model\n")

# Read and print updated file
print("\nUpdated Employee List:")
with open(emp_file, 'r') as f:
    print(f.read())

# Delete the file and verify
os.remove(emp_file)
file_exists = os.path.exists(emp_file)
if file_exists:
    print(f"❌ File still exists!")
else:
    print(f"✓ {emp_file} deleted successfully")
    print(f"✓ File exists check result: {file_exists}\n")


print("\n" + "=" * 70)
print("SECTION 4: LIST, SET, DICTIONARY & TUPLES (6 Marks)")
print("=" * 70)

# ============================================================================
# Q8: List Operations (2 Marks)
# ============================================================================
print("\n[Q8] List Operations")
print("-" * 70)

# Create a list of 5 student names
students = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
print(f"Original list: {students}")

# Add 2 more names using append() and insert()
students.append("Frank")
print(f"After append('Frank'): {students}")

students.insert(2, "Grace")
print(f"After insert(2, 'Grace'): {students}")

# Remove a name using remove() and pop()
students.remove("Bob")
print(f"After remove('Bob'): {students}")

students.pop(3)  # Remove element at index 3
print(f"After pop(3): {students}")

# Sort alphabetically and print in reverse
students.sort()
print(f"Sorted alphabetically: {students}")
students.reverse()
print(f"Reversed order: {students}")

# Slice to print first 3 elements
print(f"First 3 elements (slice [0:3]): {students[0:3]}\n")


# ============================================================================
# Q9: Set and Tuple Operations (2 Marks)
# ============================================================================
print("\n[Q9] Set and Tuple Operations")
print("-" * 70)

# Create a set of 5 programming languages with 2 duplicates
languages = {"Python", "Java", "C++", "Python", "JavaScript", "C++"}
print(f"Set of languages (duplicates removed): {languages}")
print(f"Uniqueness verified: Only {len(languages)} unique languages from 6 entries")

# Create another set and perform operations
more_languages = {"Python", "Ruby", "Go"}
print(f"\nSecond set: {more_languages}")

union = languages.union(more_languages)
print(f"Union: {union}")

intersection = languages.intersection(more_languages)
print(f"Intersection: {intersection}")

difference = languages.difference(more_languages)
print(f"Difference (languages - more_languages): {difference}")

# Tuple operations
cities = ("Mumbai", "Delhi", "Bangalore", "Pune", "Mumbai")
print(f"\nTuple of cities: {cities}")

# Count occurrences
count = cities.count("Mumbai")
print(f"Count of 'Mumbai': {count}")

# Find index
index = cities.index("Delhi")
print(f"Index of 'Delhi': {index}")

# Check if city exists
exists = "Pune" in cities
print(f"'Pune' exists in tuple: {exists}")

# Try to modify tuple and handle error
try:
    cities[0] = "Kolkata"
except TypeError as e:
    print(f"❌ Cannot modify tuple: {e}\n")


# ============================================================================
# Q10: Dictionary Operations (2 Marks)
# ============================================================================
print("\n[Q10] Dictionary Operations")
print("-" * 70)

# Create a dictionary of 3 students
students_dict = {
    'student1': {'name': 'Aditya', 'age': 20, 'marks': 85},
    'student2': {'name': 'Bhavna', 'age': 21, 'marks': 92},
    'student3': {'name': 'Chetan', 'age': 20, 'marks': 78}
}
print("Original Dictionary:")
for key, value in students_dict.items():
    print(f"  {key}: {value}")

# Add a new student
students_dict['student4'] = {'name': 'Diana', 'age': 21, 'marks': 88}
print("\n✓ Added new student (Diana)")

# Update marks of existing student
students_dict['student1']['marks'] = 95
print("✓ Updated Aditya's marks to 95")

# Delete a student using del
del students_dict['student3']
print("✓ Deleted student3 (Chetan)")

# Check if key exists
exists = 'student4' in students_dict
print(f"✓ 'student4' exists: {exists}")

# Loop through and print all keys, values, items
print("\nUpdated Dictionary:")
print("Keys:", list(students_dict.keys()))
print("\nValues:")
for value in students_dict.values():
    print(f"  {value}")

print("\nAll Items:")
for key, value in students_dict.items():
    print(f"  {key}: {value}")

# Convert all student names to a list
names_list = list(students_dict.keys())
print(f"\nStudent Keys as list: {names_list}")

student_names = [v['name'] for v in students_dict.values()]
print(f"Student Names as list: {student_names}")


print("\n" + "=" * 70)
print("ALL QUESTIONS COMPLETED SUCCESSFULLY!")
print("Total Marks: 30")
print("=" * 70 + "\n")
