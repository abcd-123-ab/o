class MemberInfo:
    def __init__(self):
        self.member_name = input("Enter member name: ")
        self.age = int(input("Enter age: "))


    def display_details(self):
        print(f"Member Name : {self.member_name}")
        print(f"Age : {self.age} yrs")




class GymPlan:
    def __init__(self):
        self.monthly_fee = float(input("Enter monthly fee: "))
        self.duration_months = int(input("Enter duration (months): "))


    def display_details(self):
        print(f"Monthly Fee : {self.monthly_fee}")
        print(f"Duration : {self.duration_months} months")




class GymMembership(MemberInfo, GymPlan):
    def __init__(self):
        MemberInfo.__init__(self)
        GymPlan.__init__(self)


    def __calculate_total_fee(self):
        gross = self.monthly_fee * self.duration_months


        if self.duration_months == 12:
            discount_rate = 0.20
        elif self.duration_months == 6:
            discount_rate = 0.10
        else:
            discount_rate = 0.5


        discount = gross * discount_rate
        net = gross - discount


        print(f"Gross Amount   : {gross}")
        print(f"Discount ({int(discount_rate*100)}%)  : {discount}")
        print(f"Net Payable    : {net}")


    def display_details(self):
        print("\n Gym Membership Receipt ")
        MemberInfo.display_details(self)
        GymPlan.display_details(self)
        self.__calculate_total_fee()
        print("Membership Activated!")




g1 = GymMembership()
g1.display_details()


g2 = GymMembership()
g2.display_details()