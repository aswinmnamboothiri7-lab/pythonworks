"""1️⃣ Employee Management System

Create a parent class Employee with employee ID, name, and salary.
 Create a child class Manager with department details. 
 Display all details and calculate the annual salary.
"""
class Employee:
    def __init__(self,employee_id,name,salary):
        self.employee=employee_id
        self.name=name
        self.salary=salary
class Manager(Employee):
    def __init__(self,employee_id,name,salary,department):
        super().__init__(employee_id,name,salary)
        self.department=department
    def display_manager(self):
        print(self.name,self.department)
Manage_instance=Manager(employee_id=1223,name="aswin",salary=45000,department="developing")
Manage_instance.display_manager()