class Cart:
    def __init__(self):
        self.items = {}
        self.price = {"Book":10,"Laptop":30000}
    def add_items(self,item_name,quantity):
        self.items[item_name] = quantity
    def get_cart_items(self):
        print(self.items)
    def remove_items(self,item_name):
        del self.items[item_name]
    def update_item_quantity(self,item_name,updated_quantity):
        self.items[item_name] = updated_quantity
    def calculate_price(self):
        total_price = 0
        for item,quantity in self.items.items():
            total_price += quantity * self.price[item]
        return total_price

    
    def each_cart_item(self):
        each_item =[]
        for item in self.items.keys(): #values()
            each_item.append(item)
        return each_item 
        


cart_obj = Cart()
cart_obj.add_items("Book",3)
cart_obj.add_items("Laptop",1)
#cart_obj.get_cart_items()
print(cart_obj.each_cart_item())
cart_obj.remove_items("Book")
#cart_obj.get_cart_items()
cart_obj.update_item_quantity("Book",5)
#cart_obj.get_cart_items()
print(cart_obj.calculate_price())


