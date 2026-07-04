import math

def f(x):
    try:
        return 1 / math.acos(x*x - 1)
    except ValueError:
        raise ValueError("При данном значении x функция не существует!")

for i in range(5):
    try:
        x = float(input("Введите x: "))
        print("f(x) =", f(x))

    except KeyboardInterrupt as ex:
        print("\nОшибка KeyboardInterrupt!")
        print("Осталось {} итераций".format(5 - i - 1))

    except OverflowError:
        print("Ошибка OverflowError!")
        print("Значение слишком большое!")

    except ZeroDivisionError:
        print("Ошибка ZeroDivisionError!")
        print("Нельзя делить на ноль!")

    except ValueError as ex:
        print("Ошибка ValueError!")
        print(ex)

    except Exception as ex:
        print("Другая ошибка!")
        print(ex)