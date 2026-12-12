# Online Shopping Order Management System (Difficult – 8 Marks) 
#Create a Python program for an online shopping order system. 
#1. Create a class named Order with: 
#2. Create the following methods: 
#3. Handle the following exceptions: 
#4. Display the updated stock after order processing.
import threading

class Order:
    def __init__(self, order_id, product_name, quantity, stock):
        if not order_id.isdigit():
            raise ValueError("Invalid Order ID")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        if quantity > stock:
            raise ValueError("Ordered quantity exceeds available stock")

        self.order_id = order_id
        self.product_name = product_name
        self.quantity = quantity
        self.stock = stock

    def place_order(self):
        print("Order Processing Thread Started")
        self.update_stock()
        self.display_order()

    def update_stock(self):
        self.stock -= self.quantity
        print("Stock Update Thread Started")
        print("Stock Updated Successfully")

    def display_order(self):
        print("\nOrder Details")
        print("Order ID:", self.order_id)
        print("Product Name:", self.product_name)
        print("Quantity:", self.quantity)
        print("Available Stock:", self.stock)


try:
    order = Order("101", "Laptop", 2, 10)

    t1 = threading.Thread(target=order.place_order)
    t2 = threading.Thread(target=order.update_stock)

    t1.start()
    t1.join()

    t2.start()
    t2.join()

    print("\nFinal Available Stock:", order.stock)

except ValueError as e:
    print("Error:", e)
