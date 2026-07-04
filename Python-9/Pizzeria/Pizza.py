import time

class Pizza:
    def __init__(self, name: str, dough: str, sauce: str, filling: list[str], price: float):
        self.__name = name
        self.__dough = dough
        self.__sauce = sauce
        self.__filling = filling
        self.__price = price

    def __str__(self):
        return \
            "Название...: {}\n" \
            "Тесто......: {}\n" \
            "Соус.......: {}\n" \
            "Наполнение.: {}\n" \
            "Цена.......: {} BYN\n".format(self.__name, self.__dough, self.__sauce, self.__filling, self.__price)
    
    def get_name(self):
        return self.__name
    
    def get_dough(self):
        return self.__dough
    
    def get_sauce(self):
        return self.__sauce
    
    def get_filling(self):
        return self.__filling
    
    def get_price(self):
        return self.__price
    
    def prepare(self):
        time.sleep(1)
        print("Пицца '{}' подготовила себя!".format(self.__name))

    def bake(self):
        time.sleep(1)
        print("Пицца '{}' испекла себя!".format(self.__name))

    def cut(self):
        time.sleep(1)
        print("Пицца '{}' порезала себя!".format(self.__name))

    def pack(self):
        time.sleep(1)
        print("Пицца '{}' упаковала себя!".format(self.__name))