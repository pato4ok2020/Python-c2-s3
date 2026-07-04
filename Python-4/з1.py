MAX_AGE = 200

congratulation = \
"""
╔══════════════════════╗
║░░░░░░░░░░░░░░░░░░░░░░║
║░░░░░╔░╔╗║║╠╩╔╦╗░░░░░░║
║░░░░░║░║║╠╣╠═║║║░░░░░░║
║░░░░░╚░╩╩║║╚═║║║░░░░░░║
║░░░░░░░░░░░░░░░░░░░░░░║
║░░╔╗╔╗╗║╔╔╗╔═║║║║╔╗░░░║
║░░║║║║╠╬╣║║╠═╠╣║║╚╣░░░║
║░░╠╝╚╝╝║╚╩╩╚═║║╚╝╔╣░░░║
║░░░░░░░░░░#̞̞̞░░░░░░░░░░░║
║░░░░░░░░░░█░░░░░░░░░░░║
║░░░░░░░░▓▓▓▓▓░░░░░░░░░║
║░░░░░░░▒▒▒▒▒▒▒░░░░░░░░║
║░░░░░▄▄▄▄▄▄▄▄▄▄▄░░░░░░║
║░░░░░░░░░░░░░░░░░░░░░░║
╚══════════════════════╝
"""

months_duration = {
    1: 31,
    2: 28,
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31,
}

month_duration = None
is_leap_year = None

# Ввод даты сегодняшнего дня
print("Введите дату сегодняшнего дня: ")

day = int(input("Введите день: "))
month = int(input("Введите месяц: "))
year = int(input("Введите год: "))


# Проверка корректности ввода
if day < 1 or month < 1 or year < 1:
    print("Значение дня, месяца или года не может быть меньше 1!")
elif month > 12:
    print("Значение месяца не может быть больше 12!")
else:
    if year % 4 == 0:
        if year % 100 == 0:
            is_lear_year = year % 400 == 0
        else:
            is_lear_year = True
    else:
        is_lear_year = False
    
    if month == 2 and is_leap_year:
        month_duration = 29
    else:
        month_duration = months_duration[month]

        if day > month_duration:
            print("Количество дней в данном месяце не может быть больше чем", months_duration[month])
        else:
            today = {
                'day' : day,
                'month' : month,
                'year' : year
            }


            # Ввод даты рождения
            print("Введите свою дату рождения: ")

            day = int(input("Введите день: "))
            month = int(input("Введите месяц: "))
            year = int(input("Введите год: "))

            # Проверка корректности ввода
            if day < 1 or month < 1 or year < 1:
                print("Значение дня, месяца или года не может быть меньше 1!")
            elif month > 12:
                print("Значение месяца не может быть больше 12!")
            else:
                if year % 4 == 0:
                    if year % 100 == 0:
                        is_leap_year = year % 400 == 0
                    else:
                        is_leap_year = True
                else:
                    is_leap_year = False

                if month == 2 and is_leap_year:
                    month_duration = 29
                else:
                    month_duration = months_duration[month]

                    if day > month_duration:
                        print("Количество дней в данном месяце не может быть больше чем", months_duration[month])
                    else:
                        birthday = {
                            'day' : day,
                            'month' : month,
                            'year' : year
                        }
        
                        # Проверка правильности даты рождения
                        if birthday['year'] > today['year'] or \
                            birthday['year'] == today['year'] and birthday['month'] > today['month'] or \
                                birthday['year'] == today['year'] and birthday['month'] == today['month'] and birthday['day'] > today['day']:
                            print("Вы еще не родились!")
                        else:
                            # Вычисление кол-ва лет
                            age = today['year'] - birthday['year']

                            if today['month'] < birthday['month']:
                                age = age - 1 if age > 0 else age
                            elif today['month'] == birthday['month']:
                                if today['day'] < birthday['day']:
                                    age = age - 1 if age > 0 else age

                            if age > MAX_AGE:
                                print("Вам не может быть так много лет!")
                            elif age < 0:
                                print("Даты введены неверно!")
                            else:
                                print("Ваш возраст:", age if age != 0 else "<1")

                                if today['day'] == birthday['day'] and today['month'] == birthday['month']:
                                    print(congratulation)