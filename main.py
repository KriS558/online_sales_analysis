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

print(items.total_value())