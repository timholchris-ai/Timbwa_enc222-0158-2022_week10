#include <iostream>
#include <string>
using namespace std;

// Abstract class
class Employee
{
protected:
    string firstName;
    char initial;
    string lastName;

public:
    // Constructor
    Employee(string f, char i, string l)
    {
        firstName = f;
        initial = i;
        lastName = l;
    }

    // Pure virtual function - makes class abstract
    virtual double getSalary() const = 0;

    // Virtual destructor
    virtual ~Employee() {}
};

// Salary employee
class SalaryEmployee : public Employee
{
private:
    double monthlySalary;

public:
    SalaryEmployee(string f, char i, string l, double sal)
        : Employee(f, i, l, sal)
    {
        monthlySalary = sal;
    }

    double getSalary()
    {
        return monthlySalary;
    }
};

// Hourly employee
class HourlyEmployee : public Employee
{
private:
    double hoursWorked; // hours worked in a month
    double ratePerHour;

public:
    HourlyEmployee(string f, char i, string l, double h, double r)
        : Employee(f, i, l, h, r)
    {
        hoursWorked = h;
        ratePerHour = r;
    }

    double getSalary()
    {
        return hoursWorked * ratePerHour;
    }
};

int main()
{
    Employee* e1 = new SalaryEmployee("Robert", 'J', "Ouko", 80000);
    Employee* e2 = new HourlyEmployee("Louis", 'B', "Nigas", 160, 700);

    cout << "Salary Employee Pay: " << e1->getSalary() << endl;
    cout << "Hourly Employee Pay: " << e2->getSalary() << endl;

    delete e1;
    delete e2;

    return 0;
}
