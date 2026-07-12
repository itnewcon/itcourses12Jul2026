
Banking Systems
Hospital Systems
E-Commerce Platforms
Real Estate Portals
ERP Systems
CRM Systems

All of these use classes and objects extensively

Django itself built using OOP principles.

If you understand OOP well, Django becomes much easier.

Part 1: What is OOP ?
    Imagine we are building software for a company

    Employees
    Departments
    Projects
    Managers
    

Suppose we have blueprint of a car
    Color
    Model
    Speed

Class = blueprint
Object = Actual Item    


Class
    Object 1
    Object 2
    ...
    ...

Class = Employee

Objects:
    John
    Peter
    Smith





myclass.py
    class Employee:
        def __init__(self):
            print("Employee Created")   

    emp1 = Employee()
    emp2 = Employee()

    print(emp1)
    print(emp2)






class Employee:
    def __init__(self, x, y):
        self.name = x
        self.salary = y

    def display(self):
        print(self.name)  
        print(self.salary)      

emp1 = Employee("John",50000)
emp2 = Employee("Peter",100000)
    
emp1.display()
emp2.display()


emp1 = Employee("John",50000)
Employee.__init__(emp1,"John",50000)



Part 4 - Methods












