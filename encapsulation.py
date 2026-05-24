class Gum:
    def __init__(self, maximum_price):
        self.__maximum_price = maximum_price
    def get_maxprice(self):
        return self.__maximum_price

g = Gum(100)
print(g. get_maxprice())
