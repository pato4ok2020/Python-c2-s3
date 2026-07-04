from colorama import init, Back

init(autoreset=True)

# Ввод размеров таблицы
N = int(input("Введите N: "))
M = int(input("Введите M: "))

if N <= 0 or M <= 0:
    print("N и M должны быть больше нуля!!!")
else:
    # Ввод типа таблицы
    print("Выберите тип таблицы: ")
    print("1) обычная")
    print("2) только четные")
    print("3) только нечетные")
    print("4) только простые")
    table_type = int(input())

    if table_type <= 0 or table_type > 4:
        print("Выберить тип таблицы из предложенных!!!")
    else:
        # Выбор выделения
        hightlight_type = 0
        a = 0

        if input("Хотите выделить определенные числа?(y/n)\n") == 'y':
            print("Выделить:")
            print("1) кратные a:")
            print("2) делители a:")
            hightlight_type = int(input())
            if hightlight_type <= 0 or hightlight_type > 2:
                print("Выберить тип выделения из предложенных!!!")
                hightlight_type = -1
            else:
                a = int(input("Введите a: "))
                if a <= 0:
                    print("a должно быть больше нуля!!!")
                    hightlight_type = -1

        if hightlight_type != -1:
            # Построение таблицы
            for i in range(1, N + 1):
                for j in range(1, M + 1):
                    num = i * j

                    show = False
                    # Обычная
                    if table_type == 1:
                        show = True
                    # Только четные
                    elif table_type == 2 and num % 2 == 0:
                        show = True
                    # Только нечетные
                    elif table_type == 3 and num % 2 != 0:
                        show = True
                    # Только простые
                    elif table_type == 4:
                        if num > 1:
                            prime = True
                            for k in range(2, num // 2 + 1):
                                if num % k == 0:
                                    prime = False
                                    break
                            if prime:
                                show = True

                    # Выделять или нет
                    if show:
                        if hightlight_type == 1 and num % a == 0:
                            print(Back.GREEN + str(num), end="\t")
                        elif hightlight_type == 2 and a % num == 0:
                            print(Back.GREEN + str(num), end="\t")
                        else:
                            print(num, end="\t")
                    else:
                        print(" ", end="\t")
                print()