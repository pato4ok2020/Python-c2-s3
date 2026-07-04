import library
from os import system

filename = r'з4\library.csv'

while True:
    try:
        print("Выберите действие:")
        print("1. Показать все книги")
        print("2. Добавить новую книгу")
        print("3. Найти книгу (по названию или автору)")
        print("4. Выдать книгу (изменить статус на 'выдана')")
        print("5. Вернуть книгу (изменить статус на 'в наличии')")
        print("6. Выход")

        choose = int(input("=> "))
        
        system('cls')

        if choose == 1:
            library.show_books(filename)
        elif choose == 2:
            library.add_book(filename)
        elif choose == 3:
            library.find_books(filename)
        elif choose == 4:
            library.change_status(filename, "выдана")
        elif choose == 5:
            library.change_status(filename, "в наличии")
        elif choose == 6:
            break
        else:
            raise ValueError("Нужно выбрать вариант от 1 до 6!")
                
    except KeyboardInterrupt:
        print("Не прерывайте ввод!")
    except ValueError as ex:
        print("Неверное значение!")
        print(ex)
    except Exception as ex:
        print("Ошибка!")
        print(ex)