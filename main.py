from product import Product
from product_manager import ProductManager

products = ProductManager( [
    Product("Laptop", 749.99, 2),
    Product("Mouse", 25.0, 4)
    ] )
  
products.add_product()

products.display_info()

print(products.total_value())

