from abc import ABC, abstractmethod

# Abstract base class: Employee
class Employee(ABC):
    def __init__(self, first_name, initial, last_name):
        self.first_name = first_name
        self.initial = initial
        self.last_name = last_name

    @abstractmethod
    def get_pay(self):
        pass  # To be implemented by subclasses

    def get_full_name(self):
        return f"{self.first_name} {self.initial}. {self.last_name}"


# SalaryEmployee class
class SalaryEmployee(Employee):
    def __init__(self, first_name, initial, last_name, monthly_salary):
        super().__init__(first_name, initial, last_name)
        self.monthly_salary = monthly_salary

    def get_pay(self):
        return self.monthly_salary


# HourlyEmployee class
class HourlyEmployee(Employee):
    def __init__(self, first_name, initial, last_name, hours_worked, rate_per_hour):
        super().__init__(first_name, initial, last_name)
        self.hours_worked = hours_worked
        self.rate_per_hour = rate_per_hour

    def get_pay(self):
        return self.hours_worked * self.rate_per_hour


# ----- Test / Application -----
def main():
    # Create employees
    emp1 = SalaryEmployee("Mary", "A", "Atieno", 5000)
    emp2 = HourlyEmployee("Chris", "B", "Otieno", 160, 280)

    # Store in a list (demonstrates polymorphism)
    employees = [emp1, emp2]

    # Display employee details and pay
    for emp in employees:
        print("Employee Name:", emp.get_full_name())
        print("Pay:", emp.get_pay())
        print("-------------------")


# Run the test
if __name__ == "__main__":
    main()
