from product import Product
from product_manager import ProductManager

class Cart:
    
    cart_items=[]
    
    def __init__(self,cart_items):
        self.cart_items=cart_items
        
    def add_item(self,products):
        
        if isinstance(products,ProductManager):
            item_name=str(input("Enter the name of the item you want to add: "))
            
            while item_name != "":
                for product in products.available_products:
                    if item_name == product.name and product.quantity > 0:
                        name=item_name
                        price=product.price
                        quantity=1
                        item=Product(name,price,quantity)
                        self.cart_items.append(item)
                    else:
                        continue
                item_name=str(input("Enter the name of the item you want to add: "))
        return self.cart_items
    
    def total_value(self):
        total=0
        for item in self.cart_items:
            total+= item.price * item.quantity
            return f"The total amount payable is {total} $."
        
    def display_info(self):
        print("CART CONTENTS: ")
        for item in self.cart_items:
            print(f"Product: {item.name}")
            print(f"Price: {item.price} $")
            print(f"Quantity: {item.quantity}")
            print("")