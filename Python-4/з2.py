from random import randint

hidden_num = randint(1, 100)

user_num = None
attempts = 0

while hidden_num != user_num:
    user_num = int(input("Введите число: "))
    attempts += 1

    if user_num < hidden_num:
        print("Больше")
    elif user_num > hidden_num:
        print("Меньше")
    else:
        print("Число угадано!")

print("Число угадано с", attempts, "попытки!")