class SubscriberInfo:
    def __init__(self):
        self.mobile_no = input("Enter Mobile No: ")
        self.__balance = float(input("Enter Balance: "))


    def get_balance(self):
        return self.__balance


    def recharge(self, amount):
        self.__balance += amount




class CallService:
    def __init__(self):
        self.plan = input("Enter Plan: ")


    def make_call(self, minutes):
        cost = minutes * 1
        if cost <= self.get_balance():
            self._SubscriberInfo__balance -= cost
        else:
            print("Insufficient Balance")




class MobileAccount(SubscriberInfo, CallService):
    def __init__(self):
        SubscriberInfo.__init__(self)
        CallService.__init__(self)


    def display_result(self):
        print("\nMobile:", self.mobile_no)
        print("Plan:", self.plan)
        print("Balance:", self.get_balance())




# Objects
m1 = MobileAccount()
m2 = MobileAccount()


m1.recharge(100)
m1.make_call(50)


m2.recharge(50)
m2.make_call(80)


m1.display_result()
m2.display_result()