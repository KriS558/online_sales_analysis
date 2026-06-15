class Product:
    name=""
    price=0.0
    quantity=0
    def __init__(self, name, price, quantity):
        self.name=name
        self.price=price
        self.quantity=quantity
        
    def display_info(self):
        print(f"Product: {self.name}")
        print(f"Price: {self.price} $")
        print(f"Quantity: {self.quantity}")
        
    def change_quantity(self,quantity):
        self.quantity=quantity
        print(f"For the product: {self.name} the new quantity is equal {self.quantity}.")
        
