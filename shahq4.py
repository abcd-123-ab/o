from math import pi
class Shape:
    def __init__(self):
        self.shapename = input("Enter Name of your Shape : ")
   
    def display_result(self):
        print("Name of Shape : ",self.shapename)




class Circle(Shape):
    def __init__(self):
        super().__init__()
        self.radius = int(input("Enter value for Radius : "))
   
    def calculate_area(self):
        self.area = pi * self.radius * self.radius


    def display_result(self):
        super().display_result()
        print(f"Area for given {self.shapename} is ",self.area)  




class Rectangle(Shape):
    def __init__(self):
        super().__init__()
        self.length = int(input("Enter value for length : "))
        self.breadth = int(input("Enter value for length : "))


   
    def calculate_area(self):
        self.area = self.length * self.breadth




    def display_result(self):
        super().display_result()
        print(f"Area for given {self.shapename} is ",self.area)  




class Triangle(Shape):
    def __init__(self):
        super().__init__()
        self.base = int(input("Enter value for base : "))
        self.height = int(input("Enter value for height : "))


   
    def calculate_area(self):
        self.area = 0.5 * self.base * self.height




    def display_result(self):
        super().display_result()
        print(f"Area for given {self.shapename} is ",self.area)  




c1 = Circle()
c1.calculate_area()
c1.display_result()


r1 = Rectangle()
r1.calculate_area()
r1.display_result()


t1 = Triangle()
t1.calculate_area()
t1.display_result()


