# Parent Class 1
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Parent Class 2
class Employee:
    def __init__(self, employee_id, salary):
        self.employee_id = employee_id
        self.salary = salary

    def display_employee(self):
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)


# Child Class (Multiple Inheritance)
class Manager(Person, Employee):
    def __init__(self, name, age, employee_id, salary, department):
        Person.__init__(self, name, age)
        Employee.__init__(self, employee_id, salary)
        self.department = department   # Additional property

    def display_manager(self):
        print("----- Manager Details -----")
        self.display_person()
        self.display_employee()
        print("Department:", self.department)


# Creating object
manager1 = Manager("Rahul", 35, 101, 80000, "IT")

# Display details
manager1.display_manager()