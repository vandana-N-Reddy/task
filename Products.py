import csv
from datetime import datetime

class Product:
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"Product ID: {self.product_id}, Name: {self.name}, Price: ${self.price}, Quantity: {self.quantity}"

class Products:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        """Add a product to the inventory"""
        self.products.append(product)

    def remove_product(self, product_id):
        """Remove a product by ID"""
        self.products = [p for p in self.products if p.product_id != product_id]

    def get_product(self, product_id):
        """Get product by ID"""
        for product in self.products:
            if product.product_id == product_id:
                return product
        return None

    def update_product(self, product_id, **kwargs):
        """Update product details"""
        product = self.get_product(product_id)
        if product:
            if 'name' in kwargs:
                product.name = kwargs['name']
            if 'price' in kwargs:
                product.price = kwargs['price']
            if 'quantity' in kwargs:
                product.quantity = kwargs['quantity']

    def list_all_products(self):
        """List all products"""
        return self.products

    def save_to_csv(self, filename):
        """Save products to CSV file"""
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Product ID', 'Name', 'Price', 'Quantity'])
            for product in self.products:
                writer.writerow([product.product_id, product.name, product.price, product.quantity])

    def load_from_csv(self, filename):
        """Load products from CSV file"""
        try:
            with open(filename, 'r') as f:
                reader = csv.reader(f)
                next(reader)  # Skip header
                for row in reader:
                    if row:
                        product = Product(row[0], row[1], float(row[2]), int(row[3]))
                        self.add_product(product)
        except FileNotFoundError:
            print(f"File {filename} not found")
