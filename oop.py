class Item:
    pay_rate = 0.8
    all = []
    def __init__(self, name:str, price:float, quantity=0):
        assert price >= 0, f"Price {price} is not greater than or equal to zero"
        assert quantity >= 0, f"Quantity {quantity} is not greater than or equal to zero"
        self.name = name
        self.price = price
        self.quantity = quantity

        Item.all.append(self)


    def calculate_total_price(self):
        return  self.price * self.quantity


    def apply_discount(self):
        self.price = self.price * self.pay_rate

    def __repr__(self):
        return f"Item ('{self.name}',{self.price}, {self.quantity})"
   






# # print(Item.__dict__)
# item1.apply_discount()
# print(item1.price)

# item2.pay_rate = 0.7
# item2.apply_discount()
# print(item2.price)




# for instance in Item.all:
#     print(instance.price)

print(Item.all)