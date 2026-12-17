# Name: Geet Vegad | Roll No: RU-25-10525 | Unit: 3 | Question: 3.2
# Employee payroll using inheritance and polymorphism

class Employee:                          # base (parent) class
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department, end=" | ")

class FullTimeEmployee(Employee):        # child class
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):          # method overriding
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance      # percentage

    def calculate_salary(self):
        return self.base_salary * self.attendance / 100

# Alag alag type ke objects ek hi list mein
staff = [
    FullTimeEmployee(101, "Aarav", "CSE", 50000, 10000, 5000, 3000),
    FullTimeEmployee(102, "Meera", "Maths", 45000, 9000, 4500, 2000),
    PartTimeEmployee(201, "Rohan", "Physics", 800, 90),
    PartTimeEmployee(202, "Sneha", "English", 700, 70),
    Intern(301, "Kabir", "CSE", 10000, 85),
    Intern(302, "Isha", "Admin", 8000, 95),
]

print("===== MONTHLY PAYROLL =====")
total = 0
for emp in staff:                          # polymorphism: same call, alag result
    emp.display_info()
    salary = emp.calculate_salary()
    print("Salary =", salary)
    total += salary
print("Total expenditure =", total)
