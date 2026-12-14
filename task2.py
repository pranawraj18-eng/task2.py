class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary

class Developer(Employee):
    def calculate_salary(self):
        return self.basic_salary + (self.basic_salary * 20 / 100)

class Manager(Employee):
    def calculate_salary(self):
        return self.basic_salary + (self.basic_salary * 30 / 100)

class Intern(Employee):
    def calculate_salary(self):
        return self.basic_salary + 2000

employees = [
    Developer("Arun", 50000),
    Manager("Priya", 60000),
    Intern("Kumar", 20000)
]

for emp in employees:
    print("Employee Name:", emp.name)
    print("Role         :", type(emp).__name__)
    print("Total Salary :", emp.calculate_salary())
    print()