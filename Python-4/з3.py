from os import system
from random import randint

options = {
    1: 'Камень',
    2: 'Ножницы',
    3: 'Бумага'
}

game_results = {
    'Победа': 0,
    'Поражение': 0,
    'Ничья': 0
}

print("Во что играть?")
print("1) Режим до 1 победы")
print("2) Режим до 3 побед")
print("3) Не хочу играть")
choice = int(input("=> "))

if choice == 1 or choice == 2:
    is_continue = True

    while is_continue:
        if choice == 1:
            system("cls")

            computer_choice = randint(1, 3)

            print("Выберите:")
            for key in options:
                print("{}) {}".format(key, options[key]))
            user_choice = int(input("=> "))

            while not 1 <= user_choice <= 3:
                system("cls")
                print("Неверный выбор!")
                print("Выберите:")
                for key in options:
                    print("{}) {}".format(key, options[key]))
                user_choice = int(input("=> "))

            system("cls")

            print("Вы -", options[user_choice])
            print("Компьютер -", options[computer_choice])
            print()

            if user_choice == computer_choice:
                result = 'Ничья'
            elif user_choice % 3 + 1 == computer_choice:
                result = 'Победа'
            else:
                result = 'Поражение'

            print(result, '!', sep='', end='\n\n')
            game_results[result] += 1
        
        else: 
            finished_games = 0
            mid_result_games = 0

            while finished_games < 3:
                system("cls")

                computer_choice = randint(1, 3)

                print("Выберите:")
                for key in options:
                    print("{}) {}".format(key, options[key]))
                user_choice = int(input("=> "))

                while not (0 < user_choice < 4):
                    system("cls")
                    print("Неверный выбор!")
                    print("Выберите:")
                    for key in options:
                        print("{}) {}".format(key, options[key]))
                    user_choice = int(input("=> "))

                system("cls")

                print("Вы -", options[user_choice])
                print("Компьютер -", options[computer_choice])
                print()

                if user_choice == computer_choice:
                    result = 'Ничья'
                    score = 0
                elif user_choice % 3 + 1 == computer_choice:
                    result = 'Победа'
                    score = 1
                else:
                    result = 'Поражение'
                    score = -1

                mid_result_games += score
                print(result, '!', sep='', end='\n\n')
                finished_games += 1
                system("pause")

            system("cls")

            if mid_result_games > 0:
                result = 'Победа'
            elif mid_result_games == 0:
                result = 'Ничья'
            else:
                result = 'Поражение'

            print("Итого: ", result, '!', sep='', end='\n\n')
            game_results[result] += 1

        print("Победы:", game_results['Победа'])
        print("Поражения:", game_results['Поражение'])
        print("Ничьи:", game_results['Ничья'])

        print("Продолжить играть?(y/n)")
        is_continue_input = input("=> ")
        if is_continue_input == "y":
            is_continue = True
        elif is_continue_input == "n":
            is_continue = False
        else:
            while True:
                system("cls")
                print("Неверный ввод!")
                print("Продолжить играть?(y/n)")
                is_continue_input = input("=> ")
                if is_continue_input == "y":
                    is_continue = True
                    break
                elif is_continue_input == "n":
                    is_continue = False
                    break

    system("cls")
    print("Победы:", game_results['Победа'])
    print("Поражения:", game_results['Поражение'])
    print("Ничьи:", game_results['Ничья'])

else:
    print(":(")