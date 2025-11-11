class Product:
    def __init__(self, name, price, quantity):
        self.__name = name  # Encapsulation: private attribute
        self.__price = price # Encapsulation: private attribute
        self.__quantity = quantity # Encapsulation: private attribute

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    def decrease_quantity(self, amount):
        if self.__quantity >= amount:
            self.__quantity -= amount
            return True
        return False

    def __str__(self): # Abstraction: provides a simple string representation
        return f"Product: {self.__name}, Price: ₹{self.__price:.2f}, Quantity: {self.__quantity}"

class Inventory:
    def __init__(self):
        self.__products = {}  # Encapsulation: private dictionary to store products
        self.__total_earnings = 0.0 # Encapsulation: private attribute

    def add_product(self, product):
        if product.get_name() not in self.__products:
            self.__products[product.get_name()] = product
            print(f"Product '{product.get_name()}' added to inventory.")
        else:
            print(f"Product '{product.get_name()}' already exists. Use update if needed.")

    def purchase_product(self, product_name, quantity):
        if product_name in self.__products:
            product = self.__products[product_name]
            if product.decrease_quantity(quantity): # Method Overriding concept applied here
                self.__total_earnings += product.get_price() * quantity
                print(f"Purchased {quantity} units of '{product_name}'.")
                return True
            else:
                print(f"Insufficient stock for '{product_name}'. Available: {product.get_quantity()}")
        else:
            print(f"Product '{product_name}' not found in inventory.")
        return False

    def show_stock(self): # Abstraction: exposes only necessary information
        print("\n--- Available Stock ---")
        if not self.__products:
            print("Inventory is empty.")
            return
        for product_name, product in self.__products.items():
            print(product)

    def get_total_earnings(self): # Abstraction: exposes only necessary information
        return self.__total_earnings

# Example Usage
if __name__ == "__main__":
    inventory_system = Inventory()

    # Add products
    product1 = Product("Laptop", 12000.00, 10)
    product2 = Product("Mouse", 250.50, 50)
    product3 = Product("Keyboard", 750.00, 20)

    inventory_system.add_product(product1)
    inventory_system.add_product(product2)
    inventory_system.add_product(product3)

    inventory_system.show_stock()

    # Purchase products
    inventory_system.purchase_product("Laptop", 3)
    inventory_system.purchase_product("Mouse", 30)
    inventory_system.purchase_product("Keyboard", 20) # Attempt to purchase more than available

    inventory_system.show_stock()

    # Show total earnings
    print(f"\nTotal Earnings: ₹{inventory_system.get_total_earnings():.2f}")