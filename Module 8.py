class ItemToPurchase:
    def __init__(self, item_name="none", item_price=0.0, item_quantity=0, item_description="none"):
        self.item_name = item_name
        self.item_price = float(item_price)
        self.item_quantity = int(item_quantity)
        self.item_description = item_description

    def print_item_cost(self):
        total_cost = self.item_price * self.item_quantity
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price:.2f} = ${total_cost:.2f}")
        return total_cost

class ShoppingCart:
    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    def add_item(self, item):
        self.cart_items.append(item)

    def remove_item(self, item_name):
        for item in self.cart_items:
            if item.item_name == item_name:
                self.cart_items.remove(item)
                return
        print("Item not found in cart. Nothing removed.")

    def modify_item(self, item_to_modify):
        for item in self.cart_items:
            if item.item_name == item_to_modify.item_name:
                # Per instructions: only modify quantity if it's not 0
                if item_to_modify.item_quantity != 0:
                    item.item_quantity = item_to_modify.item_quantity
                return
        print("Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self):
        return sum(item.item_quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        return sum(item.item_price * item.item_quantity for item in self.cart_items)

    def print_total(self):
        print(f"\n{self.customer_name}'s Shopping Cart - {self.current_date}")
        print(f"Number of Items: {self.get_num_items_in_cart()}")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            for item in self.cart_items:
                item.print_item_cost()
            print(f"Total: ${self.get_cost_of_cart():.2f}")

    def print_descriptions(self):
        print(f"\n{self.customer_name}'s Shopping Cart - {self.current_date}")
        print("Item Descriptions")
        for item in self.cart_items:
            print(f"{item.item_name}: {item.item_description}")

def print_menu(cart):
    menu = ("\nMENU\n"
            "a - Add item to cart\n"
            "r - Remove item from cart\n"
            "c - Change item quantity\n"
            "i - Output items' descriptions\n"
            "o - Output shopping cart\n"
            "q - Quit\n")
    command = ""
    while command != 'q':
        print(menu)
        command = input("Choose an option: ").lower().strip()
        
        if command == 'a':
            name = input("Enter the item name: ")
            desc = input("Enter the item description: ")
            price = float(input("Enter the item price: "))
            qty = int(input("Enter the item quantity: "))
            cart.add_item(ItemToPurchase(name, price, qty, desc))
        elif command == 'r':
            name = input("Enter name of item to remove: ")
            cart.remove_item(name)
        elif command == 'c':
            name = input("Enter the item name: ")
            qty = int(input("Enter the new quantity: "))
            # Create temporary object as required by rubric
            cart.modify_item(ItemToPurchase(item_name=name, item_quantity=qty))
        elif command == 'i':
            cart.print_descriptions()
        elif command == 'o':
            cart.print_total()

if __name__ == "__main__":
    name = input("Enter customer's name: ")
    date = input("Enter today's date: ")
    cart = ShoppingCart(name, date)
    print(f"\nCustomer name: {name}\nToday's date: {date}")
    print_menu(cart)