"""
    Аникеев Степан
    Лабораторная работа №2. Ввод-вывод. Переменные, простые типы данных.
    Вариант-1
    Написать программу для специального банкомата. Банкомат должен оптимальным способом
    выдавать любую веденную пользователем сумму: вначале выдаются крупные банкноты, потом меньше
    и так вплоть до наименьшей (включая монеты). Например, пользователь запрашивает в банкомате сумму
    в 597 евро, программа выводит сообщение: 
    597 евро = 500*1 + 200*0 + 100*0 + 50*1 + 20*2 + 10*0 + 5*1 + 2*1 + 1*0
    Валюту выберите самостоятельно. Выполните задание с учетом действующих для нее номиналов банкнот
    (монет)
    Валюта: BYN
"""

banknotes = [500, 200, 100, 50, 20, 10, 5, 2, 1]
coins = [0.5, 0.2, 0.1, 0.05, 0.02, 0.01]

banknote_amounts = []
coin_amounts = []

price = round(float(input("Введите сумму: ")), 2)
price_buf = price

# Выдача банкнот
for banknote in banknotes:
    banknote_amount = 0

    while price_buf >= banknote:
        price_buf -= banknote
        banknote_amount += 1
    
    banknote_amounts.append(banknote_amount)

# Выдача монет
for coin in coins:
    coin_amount = 0

    while price_buf > coin or abs(price_buf - coin) <= 1E-10:
        price_buf -= coin
        coin_amount += 1

    coin_amounts.append(coin_amount)

# Выдача всей суммы
print(f"{price} BYN = ", end='')

for i in range(0, len(banknotes)):
    print(f"{banknotes[i]}*{banknote_amounts[i]}", end='')
    print(" + ", end='')

for i in range(0, len(coins)):
    print(f"{coins[i]}*{coin_amounts[i]}", end='')
    if i != len(coins) - 1:
        print(" + ", end='')
    else:
        print()