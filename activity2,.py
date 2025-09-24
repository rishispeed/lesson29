class Computer:
    def __init__(self):
        self.__Maxprice = 900   

    def sell(self):
        print(f"Selling price: {self.__Maxprice}")

    def setMaxPrice(self, price):
        self.__Maxprice = price


c = Computer()


c.sell()

c.__Maxprice = 100
c.sell()   

c.setMaxPrice(1000)
c.sell()   
