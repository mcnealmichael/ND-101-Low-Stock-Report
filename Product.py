# Product class that creates a product
class Product():
    def __init__(self, name, quantity, reorder_point):
        self.name = name
        self.quantity = quantity
        self.reorder_point = reorder_point