def calculate_bonus(salary, role):
    if role == "Manager":
        return salary * 0.20
    elif role == "Staff":
        return salary * 0.10
    else:
        return salary * 0.05


def calculate_total_salary(salary, bonus):
    return salary + bonus


class Employee:
    def __init__(self, name, role, salary, department):
        self.name = name
        self.role = role
        self.salary = salary
        self.department = department

    def display_info(self):
        return f"Name: {self.name}, Role: {self.role}, Department: {self.department}"

    def compute_salary(self):
        bonus = calculate_bonus(self.salary, self.role)
        return calculate_total_salary(self.salary, bonus)


class Manager(Employee):
    def compute_salary(self):
        bonus = self.salary * 0.25
        return self.salary + bonus


class Intern(Employee):
    def compute_salary(self):
        bonus = self.salary * 0.03
        return self.salary + bonus