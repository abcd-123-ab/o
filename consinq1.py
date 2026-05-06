class ConsumerInfo:
    def __init__(self):
        self.consumer_name = input("Enter Consumer Name: ")
        self.consumer_id = input("Enter Consumer ID: ")
        self.__units_consumed = int(input("Enter Units Consumed: "))


    @property
    def units(self):
        return self.__units_consumed


    def display_result(self):
        print("Name:", self.consumer_name)
        print("ID:", self.consumer_id)
        print("Units:", self.units)




class ElectricityBill(ConsumerInfo):
    def __init__(self):
        super().__init__()
        self.connection_type = input("Enter Connection Type (Domestic/Commercial): ")


    def calculate_bill(self):
        units = self.units #avoids repeated property calls.  


        if units <= 100:
            self.bill_amount = self.units *  3
        elif units <= 300:
            self.bill_amount = (100 * 3) + ((units - 100) * 5)
        else:
            self.bill_amount = (100 * 3) + (200 * 5) + ((units - 300) * 7)






    def display_result(self):
        print("\n--- Electricity Bill ---")
        print("Name:", self.consumer_name)
        print("ID:", self.consumer_id)
        print("ID:", self.connection_type)
        print("Units:", self.units)
        print("Total Bill:", self.bill_amount)


obj1 = ElectricityBill()
obj1.calculate_bill()
obj1.display_result()


obj2 = ElectricityBill()
obj2.calculate_bill()
obj2.display_result()
