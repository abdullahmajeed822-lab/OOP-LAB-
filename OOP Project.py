
class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self):
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter quantity: "))

        self.products[name] = {
            "price": price,
            "quantity": quantity
        }

        print("Product added successfully!")

    def view_products(self):
        if len(self.products) == 0:
            print("No products available")
        else:
            for name, details in self.products.items():
                print("Product:", name)
                print("Price:", details["price"])
                print("Quantity:", details["quantity"])
                print("------------------")

    def search_product(self):
        name = input("Enter product name: ")

        if name in self.products:
            print("Product Found!")
            print("Price:", self.products[name]["price"])
            print("Quantity:", self.products[name]["quantity"])
        else:
            print("Product not found")

    def update_quantity(self):
        name = input("Enter product name: ")

        if name in self.products:
            quantity = int(input("Enter new quantity: "))
            self.products[name]["quantity"] = quantity
            print("Quantity updated!")
        else:
            print("Product not found")

    def delete_product(self):
        name = input("Enter product name: ")

        if name in self.products:
            del self.products[name]
            print("Product deleted successfully!")
        else:
            print("Product not found")


inventory = Inventory()

while True:
    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Quantity")
    print("5. Delete Product")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        inventory.add_product()
    elif choice == "2":
        inventory.view_products()
    elif choice == "3":
        inventory.search_product()
    elif choice == "4":
        inventory.update_quantity()
    elif choice == "5":
        inventory.delete_product()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
