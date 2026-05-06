class CustomerInfo:
    def __init__(self):
        self.customer_name = input("Enter Customer Name: ")




class OrderDetails:
    def __init__(self):
        self.price_per_item = float(input("Enter Price per Item: "))
        self.quantity = int(input("Enter Quantity: "))


    def calculate_total(self):
        return self.price_per_item * self.quantity


    def apply_discount(self):
        total = self.calculate_total()
        if total > 500:
            return total * 0.90  
        return total




class OrderSummary(CustomerInfo, OrderDetails):
    order_count = 0


    def __init__(self):
        CustomerInfo.__init__(self)
        OrderDetails.__init__(self)
        OrderSummary.order_count += 1


    def display_order(self):
        total = self.calculate_total()
        final = self.apply_discount()


        print("\n--- Order Summary ---")
        print("Customer:", self.customer_name)
        print("Price per Item:", self.price_per_item)
        print("Quantity:", self.quantity)
        print("Total:", total)
        print("Final Amount:", final)


    @classmethod
    def total_orders(cls):
        print("\nTotal Orders:", cls.order_count)




# Main
o1 = OrderSummary()
o1.display_order()


o2 = OrderSummary()
o2.display_order()


OrderSummary.total_orders()
