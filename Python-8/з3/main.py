from module import get_cinema_load, get_cinema_seats, print_seat_status
from pathlib import Path

filename = Path(__file__).parent / r'.\cinema.txt'

try:
    with open(file=filename, mode='r') as file:
        cinema = get_cinema_seats(file)
        i = 1
        for row in cinema:
            print("{}:\t{}".format(i, " ".join(row)))
            i += 1 

    if cinema == []:
        raise ValueError("Не удалось считать данные из " + str(filename))

    get_cinema_load(cinema)

    while True:
        row = int(input("Введите номер ряда: "))
        seat_number = int(input("Введите номер сидения: "))

        if row > len(cinema) or row < 1:
            print("Вы вышли за пределы количества рядов!")
            continue

        if seat_number > len(cinema[row - 1]) or seat_number < 1:
            print("Вы вышли за пределы количества мест!")
            continue

        print_seat_status(row, seat_number, cinema)

    
except ValueError as ex:
    print("Неверное значение!")
    print(ex)