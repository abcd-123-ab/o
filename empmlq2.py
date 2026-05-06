class Employee:
    def __init__(self):
        self.name = input("Enter Name: ")
        self.__salary = float(input("Enter Salary: "))


    # Getter
    @property
    def salary(self):
        return self.__salary


    # Setter without this you won’t be able to change value of salary as we discussed in class 
    @salary.setter
    def salary(self, value):
        self.__salary = value




    def calculate_salary(self):
        self.salary = self.salary + 2000


    def display_result(self):
        print("Name:", self.name)
        print("Final Salary:", self.salary)




class Manager(Employee):
    def calculate_salary(self):
        super().calculate_salary()
        self.salary = self.salary + (0.10 * self.salary)




class ProjectManager(Manager):
    def calculate_salary(self):
        super().calculate_salary()
        self.salary = self.salary + (0.20 * self.salary)




obj1 = ProjectManager()
obj1.calculate_salary()
obj1.display_result()


print()


obj2 = ProjectManager()
obj2.calculate_salary()
obj2.display_result()
