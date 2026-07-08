from product import Product
from product_manager import ProductManager
from cart import Cart

products = ProductManager( [
    Product("Laptop", 749.99, 2),
    Product("Mouse", 25.0, 4)
    ] )
  
products.add_product()

products.display_info()

print(products.total_value())

items=Cart([])

items.add_item(products)

items.display_info()
products.remove_product("Keyboard")

prod_name=str(input("Enter the name of the product for which you are changing the quantity: "))

while prod_name != "":
    n=0
    for i in range(0,len(products.available_products)):
        product=products.available_products[i]
        
        if prod_name == product.name:
            new_quantity=int(input("Enter the new quantity: "))
            product.change_quantity(new_quantity)
            n+=1
        else:
            continue
    
    if n==0:
        print("This product is not available.")    
    prod_name=str(input("Enter the name of the product for which you are changing the quantity: "))

print(items.total_value())