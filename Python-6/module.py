import math

def f1(x):
    """Функция f1 преобразует свой единственный параметр к типу числа с плавающей точкой и возвращает его модуль"""

    return math.fabs(float(x))

def f2(*args, **kwargs):
    """Функция f2 вычисляет сумму своих именованных аргументов"""
    return sum(kwargs.values())

def f3(n, a, d):
    """Функция f3 генерирует первые n элементов арифметической прогрессии с разностью d, первый член которой имеет значение a. Параметры функции: n, a, d"""

    gen = (a + d * (i) for i in range(n))
    return gen


def f4(f):
    """Возвращаемая f4 функция должна возвращать количество цифр в двоичной записи результата f"""
    def output_func(*args, **kwargs):
        return int.bit_length(f(*args, **kwargs))

    return output_func