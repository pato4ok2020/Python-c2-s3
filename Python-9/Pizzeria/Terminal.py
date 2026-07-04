from .Order import Order
from .Pizza import Pizza
from os import system
import re

class Terminal:
    def __init__(self, menu: list[Pizza]):
        self.__menu = menu
        self.__order = Order()
        self.__order_accept = False

    def display_commands(self):
        if self.__order_accept:
            print("Терминал:")
            print("1) Показать заказ")
            print("2) Отменить заказ")
            print("3) Оплата") 
            print("4) Выход")
        else:
            print("Терминал:")
            print("1) Вывести меню")
            print("2) Выбрать пиццу") 
            print("3) Показать заказ") 
            print("4) Подтверждение заказа") 
            print("5) Отменить заказ")
            print("6) Выход")
    
    def display_menu(self):
        for i in range(len(self.__menu)):
            print(i + 1, ":\n", self.__menu[i], sep="")

    def choose_pizza(self):
        self.display_menu()

        pizza_numbers = tuple(map(int, input("Введите номера пицц, которые хотите заказать: ").split()))
        for pizza_number in pizza_numbers:
            if pizza_number < 1 or pizza_number > len(self.__menu):
                raise ValueError("В меню нет такого номера!")   
        for pizza_number in pizza_numbers:
            self.__order.add(self.__menu[pizza_number - 1])

        print("Пиццы добавлены в заказ!")

    def accept_order(self):
        if self.__order.empty():
            raise ValueError("Нельзя подтвердить пустой заказ!")
        
        self.__order_accept = True

    def clear_order(self):
        self.__order = Order()
        self.__order_accept = False

    def payment(self):
        print(self.__order)

        print("Выберите способ оплаты:")
        print("1) Наличными")
        print("2) Картой")
        choose = int(input("=> "))
        
        if choose == 1:
            cash = int(input("Сколько у вас BYN?\n"))
            cash -= self.__order.price()
            if cash < 0:
                print("У вас недостаточно наличных! Заказ отменен!")
                self.clear_order()
                return
            print("Заказ оплачен ваша сдача:", cash)
        elif choose == 2:
            while True:
                card_number = input("Введите номер банковской карты: ")
                card_PIN = input("Введите пин-код: ")
                card_CVC = input("Введите 3 цифры с обратной стороны карты: ")

                if \
                    not re.fullmatch(r"\d\d\d\d \d\d\d\d \d\d\d\d \d\d\d\d", card_number) or \
                    len(card_PIN) != 4 or \
                    len(card_CVC) != 3:
                    print("Неверные данные! Повторите попытку!")
                else:
                    print("Оплата прошла!")
                    break
        else:
            raise ValueError("Неверный выбор, выберите 1 или 2!")
        
        print("Заказ отправлен на готовку!")
        self.__order.make()
        print("Приятного аппетита!")
        self.clear_order()

    def process_command(self, command):
        system("cls")
        if self.__order_accept:
            if command == 1:
                print("Ваш заказ:")
                print(self.__order)
            elif command == 2:
                self.clear_order()
                print("Заказ отменен!")
            elif command == 3:
                self.payment()
            elif command == 4:
                raise SystemExit("Выход из терминала!")
            else:
                raise ValueError("Такой команды нет!")
        else:
            if command == 1:
                self.display_menu()
            elif command == 2:
                self.choose_pizza()
            elif command == 3:
                print("Ваш заказ:")
                print(self.__order)
            elif command == 4:
                self.accept_order()
            elif command == 5:
                self.clear_order()
                print("Заказ отменен!")
            elif command == 6:
                raise SystemExit("Выход из терминала!")
            else:
                raise ValueError("Такой команды нет!")