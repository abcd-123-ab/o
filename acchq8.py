class Account:
    def __init__(self):
        self.holder_name = input("Enter Holder Name: ")
        self.balance = float(input("Enter Balance: "))


    def display_result(self):
        print("Name:", self.holder_name)




class SavingsAccount(Account):
    def __init__(self):
        super().__init__()
        self.original_balance = self.balance


    def add_interest(self):
        interest = self.balance * 0.04
        self.balance = self.balance + interest


    def display_result(self):
        print("\n--- Savings Account ---")
        super().display_result()
        print("Original Balance:", self.original_balance)
        print("Updated Balance:", self.balance)








class CurrentAccount(Account):
    def __init__(self):
        super().__init__()
        self.original_balance = self.balance


    def add_interest(self):
        interest = self.balance * 0.02
        self.balance = self.balance + interest


    def display_result(self):
        print("\n--- Current Account ---")
        super().display_result()
        print("Original Balance:", self.original_balance)
        print("Updated Balance:", self.balance)




obj1 = SavingsAccount()
obj1.add_interest()
obj1.display_result()


obj2 = CurrentAccount()
obj2.add_interest()
obj2.display_result()

