from .Pizza import Pizza

class Order:
    __orders_counter = 0
    
    def __init__(self):
        self.__pizzas = []
        Order.__orders_counter += 1
        self.__order_number = Order.__orders_counter

    def __str__(self):
        result = "Заказ #" + str(self.__order_number) + "\n"
        for pizza in self.__pizzas:
            result += str(pizza) + "\n"
        result += "ИТОГО К ОПЛАТЕ: " + str(self.price()) + "\n"
        return result

    def add(self, pizza: Pizza):
        self.__pizzas.append(pizza)

    def price(self):
        price = 0

        for order in self.__pizzas:
            price += order.get_price()

        return price
    
    def make(self):
        print("Выполнение заказа:")
        for pizza in self.__pizzas:
            pizza.prepare()
            pizza.bake()
            pizza.cut()
            pizza.pack()

    def empty(self):
        return self.__pizzas == []