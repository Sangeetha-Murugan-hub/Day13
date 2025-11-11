from abc import ABC, abstractmethod

# =============================
# 1️⃣ Abstraction
# =============================
class InventoryBase(ABC):
    """Abstract Base Class for Inventory System"""

    @abstractmethod
    def add_product(self, name, price, quantity):
        pass

    @abstractmethod
    def purchase_product(self, name, quantity):
        pass

    @abstractmethod
    def show_inventory(self):
        pass


# =============================
# 2️⃣ Encapsulation
# =============================
class Inventory(InventoryBase):
    """Inventory class that manages products"""

    def __init__(self):
        self.__products = {}      # Private dictionary to store products
        self.__earnings = 0       # Private variable for total earnings

    # Public method to add product
    def add_product(self, name, price, quantity):
        if name in self.__products:
            self.__products[name]['quantity'] += quantity
        else:
            self.__products[name] = {'price': price, 'quantity': quantity}
        print(f"\n✅ Product '{name}' added successfully!")

    # =============================
    # 3️⃣ Method Overriding (Polymorphism)
    # =============================
    def purchase_product(self, name, quantity):
        if name not in self.__products:
            print(f"❌ Product '{name}' not found in inventory.")
            return

        product = self.__products[name]

        if product['quantity'] < quantity:
            print(f"⚠️ Only {product['quantity']} units of '{name}' available.")
            return

        total_price = product['price'] * quantity
        product['quantity'] -= quantity  # Update stock
        self.__earnings += total_price   # Update earnings
        print(f"🛒 Purchased {quantity} '{name}' for ₹{total_price}. Stock updated!")

    # Show all products
    def show_inventory(self):
        print("\n📦 Available Inventory:")
        if not self.__products:
            print("No products in stock.")
        else:
            for name, details in self.__products.items():
                print(f"- {name}: ₹{details['price']} | Quantity: {details['quantity']}")

        print(f"\n💰 Total Earnings: ₹{self.__earnings}")

    # Optional Getter (Encapsulation)
    def get_earnings(self):
        return self.__earnings


# =============================
# 4️⃣ Main Menu
# =============================
def main():
    inventory = Inventory()

    while True:
        print("\n=== 🏪 Inventory Management System ===")
        print("1. Add Product")
        print("2. Purchase Product")
        print("3. Show Inventory")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter Product Name: ")
            price = float(input("Enter Product Price: "))
            quantity = int(input("Enter Product Quantity: "))
            inventory.add_product(name, price, quantity)

        elif choice == '2':
            name = input("Enter Product Name: ")
            quantity = int(input("Enter Quantity to Purchase: "))
            inventory.purchase_product(name, quantity)

        elif choice == '3':
            inventory.show_inventory()

        elif choice == '4':
            print("👋 Exiting Inventory System. Thank you!")
            break

        else:
            print("❌ Invalid choice. Try again.")


# =============================
# 5️⃣ Run Program
# =============================
if __name__ == "__main__":
    main()
