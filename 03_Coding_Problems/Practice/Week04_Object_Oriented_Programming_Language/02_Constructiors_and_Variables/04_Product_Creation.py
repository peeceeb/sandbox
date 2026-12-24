"""
Create a class called Product with the following requirements:
1. Constructor accepts name, price, and quantity.
2. Create a method calculate_total() that returns price × quantity.
3. Create a method display_product() that prints the product name and total price.
Create two objects:
Product	Price	Quantity
Laptop	50000	2
Mouse	500	3
Expected output:
Laptop 100000
Mouse 1500


Write the complete Python code independently. I'll evaluate your final Day 1 assessment after reviewing it.
"""

class Product:
    def __init__(self, name, price, quantity):
        self.name=name
        self.price=price
        self.quantity=quantity

    def calculate_total(self):
        total=self.price*self.quantity
        return total

    def display_product(self):
        print(self.name, self.calculate_total())

Item1=Product("Laptop",50000,2)
Item2=Product("Mouse",500,3)

Item1.display_product()
Item2.display_product()
