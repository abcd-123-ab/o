import random


class vehicle:
    def __init__(self):
        self.owner = input("Enter Name of Owner : ")
        self.reg_no = random.randint(1000,2000)




    def display_details(self):
        print("Owner name is ", self.owner)
        print("Owner reg no ", self.reg_no)




class MotorVehicle(vehicle):
    def __init__(self):
        super().__init__()
        self.__engine_cc = int(input("Enter engine CC : "))


    @property
    def engine_cc(self):
        return self.__engine_cc




class Car(MotorVehicle):
    def __init__(self):
        super().__init__()
        self.seats = int(input("Enter Seats : "))


    def __tax(self):
        print("Engine CC is ", self.engine_cc)
        if self.engine_cc > 1500:
            self.tax = 8000
        else:
            self.tax = 4000
        print("Your have to pay ", self.tax)
   
    def display_details(self):
       super().display_details()
       self.__tax()
       


obj1 = Car()
obj1.display_details()




obj2 = Car()
obj2.display_details()

