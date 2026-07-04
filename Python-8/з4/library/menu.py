import csv
from tabulate import tabulate
from .additional import *

def show_books(filename):
    with open(file=filename, mode='r', encoding="UTF-8") as file:
        reader = csv.reader(file)
        print(tabulate(reader, headers="firstrow", tablefmt="grid"))

def find_books(filename):
    print("Выберите по чему искать: ")
    print("1) По названию")
    print("2) По автору")
    choose = int(input("=> "))
    if choose == 1:
        search_str = input_title()
        search_criteria = TITLE
    elif choose == 2:
        search_str = input_author()
        search_criteria = AUTHOR
    else:
        raise ValueError("Нужно выбрать число 1 или 2!")
    
    with open(file=filename, mode='r', encoding='UTF-8') as file_read:
        reader = csv.DictReader(file_read)
        
        books = []
        for row in reader:
            if row[search_criteria].lower() == search_str.lower():
                books.append(row.values())
    
    if books == []:
        print("Ничего не удалось найти :(")
    else:
        books.insert(0, [ISBN, TITLE, AUTHOR, YEAR, STATUS])
        print(tabulate(books, headers='firstrow', tablefmt="grid"))

def change_status(filename, status):
    isbn = input_isbn()

    with open(file=filename, mode='r', encoding='UTF-8') as file:
        csv_library = list(csv.DictReader(file))

    for row in csv_library:
        if row[ISBN] == isbn:
            if row[STATUS] == status:
                raise ValueError("Эта книга уже имеет статус: {}".format(status))

            row[STATUS] = status
            break
    else:
        raise ValueError("Книги с таким ISBN не существует!")

    with open(file=filename, mode='w', newline='', encoding='UTF-8') as file:
        writer = csv.DictWriter(file, fieldnames=[ISBN, TITLE, AUTHOR, YEAR, STATUS])
        writer.writeheader()
        writer.writerows(csv_library)

def add_book(filename):
    isbn = input_isbn()
    if is_has_book(filename, isbn):
        raise ValueError("Книга с таким ISBN уже существует!")
            
    title = input_title()
    author = input_author()
    year = input_year()

    with open(file=filename, mode='a', newline='', encoding='UTF-8') as file_write:
        writer = csv.writer(file_write)
   
        writer.writerow([isbn, title, author, str(year), 'в наличии'])