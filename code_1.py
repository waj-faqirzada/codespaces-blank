#Testing code
class ShoppingItem:#
    def __init__(self, item_name, item_quanitity):
        self._name = item_name
        self._item_quantity = item_quanitity
    
    @property
    def item_name(self):
        return self._name
    
    @property
    def item_quantity(self):
        return self._item_quantity
    
    @item_quantity.setter
    def item_quantity(self, new_quantity):
        self._item_quantity = new_quantity

item1 = ShoppingItem("milk", 2)
item2 = ShoppingItem("apples", 3)
item3 = ShoppingItem("eggs", 4)


print(item1.item_name)
# cLass Shoppinglist:
#     def __init__(self):
#         self.items = []
        
#     def add_item(self, item):
#         if item not in self.items:
#             self.items.append(item)
    
#     def get_num_items(item):
#         if 