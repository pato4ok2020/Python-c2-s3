def get_cinema_seats(file):
    cinema = []

    for row in file:
        row_seats = row.split()
        cinema.append(row_seats)
    
    return cinema

def get_cinema_load(cinema):
    print("Загруженность зала:")
    all_free_seats = 0
    for i in range(len(cinema)):
        free_seats = 0
        for seat in cinema[i]:
            if seat == '0':
                free_seats += 1

        all_free_seats += free_seats        
        print("Ряд {}: кол-во мест - {}".format(i + 1, len(cinema[i])))
    print("Всего свободно мест:", all_free_seats)

def print_seat_status(row, seat_number, cinema):
    seat_status = cinema[row - 1][seat_number - 1]

    if seat_status == '0':
        print("Место свободно!")
    else:
        print("Место занято!")