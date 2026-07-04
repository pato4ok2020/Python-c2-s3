from pathlib import Path

filename = Path(__file__).parent / r'data.txt'

try:
    nums = input("Введите произвольное количество вещественных чисел через пробел: ").strip().split(" ")
    with open(file=filename, mode='w') as file:
        for num in nums:
            if num != "":
                file.write(str(float(num.strip())) + '\n')

except ValueError as ex:
    print("Ошибка!")
    print("Вы ввели не вещественное число!")
