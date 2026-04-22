class Descriptor:
    def __init__(self, name):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        else:
            return instance.__dict__[self.name]

    def __set__(self, instance, value):
        instance.__dict__[self.name] = value

    def __delete__(self, instance):
        del instance.__dict__[self.name]

class Person:
    name = Descriptor('name')
    age = Descriptor('age')

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

class Employee(Person):
    salary = Descriptor('salary')

    def __init__(self, name, age, salary):
        super().__init__(name, age)
        self.salary = salary

    def display_info(self):
        super().display_info()
        print(f"Salary: {self.salary}")

class Department:
    def __init__(self, name):
        self.name = name
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def display_employees(self):
        for employee in self.employees:
            employee.display_info()
            print()

department = Department('IT')
department.add_employee(Employee('John Doe', 30, 50000))
department.add_employee(Employee('Jane Doe', 25, 40000))
department.display_employees()

person = Person('Bob Smith', 40)
person.display_info()

del person.age
try:
    print(person.age)
except KeyError:
    print("Age attribute has been deleted")