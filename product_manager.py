from product import Product

class ProductManager():
    available_products=[]
    
    def __init__(self,available_products):
        self.available_products=available_products
        
    def add_product(self):
        name=str(input("Enter the name of the product you are adding: "))
        
        while name != "":
            price=float(input("Enter the price of this product: "))
            quantity=int(input("Enter the available quantity of this product: "))
            
            product=Product(name,price,quantity)
            self.available_products.append(product)
            
            name=str(input("Enter the name of the product you are adding: "))
            
        #product=Product(name,price,quantity)
        #self.available_products.append(product)
        return self.available_products
    
    def display_info(self):
        print("AVAILABLE PRODUCTS: ")
        for product in self.available_products:
            print(product.name)
            
    def total_value(self):
        total=0
        for product in self.available_products:
            total+= product.price * product.quantity
        return f"The total value of the available products amounts to {total} $."
    
    def remove_product(self,name_for_del):
        
        for product in self.available_products:
            if name_for_del==product.name:
                self.available_products.remove(product)
            else:
                continue
        return self.available_products
            
            
