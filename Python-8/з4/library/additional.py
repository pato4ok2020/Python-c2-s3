import csv
from datetime import datetime
import re

ISBN = 'ISBN'
TITLE = 'Название'
AUTHOR = 'Автор'
YEAR = 'Год издания'
STATUS = 'Статус'

def input_isbn() -> str:
    isbn = input("Введите ISBN: ")
    if not is_isbn_valid(isbn):
        raise ValueError("ISBN должен состоять из 5 частей: префикса, кода страны/языка, кода издателя, номера издания и контрольной цифры!")

    return isbn

def input_title() -> str:
    title = input("Введите название книги: ")
    if not is_title_valid(title):
        raise ValueError("Название книги не должно быть пустым!")

    return title

def input_author() -> str:
    author = input("Введите автора: ")
    if not is_author_valid(author):
        raise ValueError("Поле автора не может быть пустым!")
    
    return author

def input_year() -> int:
    year = int(input("Введите год издания: "))
    if not is_year_valid(year):
        raise ValueError("Год издания должен быть в диапазоне от 1 до текущего года!")
    
    return year

def is_isbn_valid(isbn) -> bool:
    return re.fullmatch(r"\d{3}-\d{1}-\d{3}-\d{5}-\d{1}", isbn) != None

def is_title_valid(title) -> bool:
    return len(title) != 0

def is_author_valid(author) -> bool:
    return len(author) != 0

def is_year_valid(year) -> bool:
    today = datetime.today()
    return 0 < year <= today.year

def is_has_book(filename, isbn) -> bool:
    with open(file=filename, mode='r', encoding='UTF-8') as file_read:
        reader = csv.DictReader(file_read)

        for row in reader:
            if row[ISBN] == isbn:
                return True
    
    return False