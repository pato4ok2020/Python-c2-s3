import csv
from tabulate import tabulate

NAME = 'Имя'
SURNAME = 'Фамилия'
POST = 'Должность'
SALARY = 'Зарплата'
EXPERIENCE = 'Стаж'
AVERAGE_SALARY = 'Средняя зарплата'
EMPLOYEES_AMOUNT = 'Количество сотрудников'

def split_employee(employee: dict):
    return \
        employee[SURNAME], \
        employee[NAME], \
        employee[POST], \
        employee[SALARY], \
        employee[EXPERIENCE]
        
def print_employees(employees: list[dict]):
    print(tabulate(employees, headers='keys', tablefmt="grid"))

def read_employees(filename) -> list[dict]:
    with open(file=filename, mode="r", encoding="UTF-8") as file:
        return list(csv.DictReader(file))

def write_employees(employees: list[dict], filename):
    with open(file=filename, mode='w', newline='', encoding='UTF-8') as file:
        writer = csv.DictWriter(file, fieldnames=[NAME, SURNAME, POST, SALARY, EXPERIENCE])
        writer.writeheader()
        writer.writerows(employees)
    
def sort_by_salary(employees: list[dict]):
    return sorted(employees, key=lambda employee: float(employee[SALARY]), reverse=True)

def print_sort_by_salary_employees(employees: list[dict]):
    print("ПО УБЫВАНИЮ ЗАРПЛАТ")
    print_employees(sort_by_salary(employees))

def print_top_employees(employees: list[dict]):
    sorted_employees = sort_by_salary(employees)

    print("ТОП-3 САМЫХ ВЫСОКООПЛАЧИВАЕМЫХ СОТРУДНИКОВ")
    for i in range(3):
        if sorted_employees[i]:
            surname, name, post, salary, _ = split_employee(sorted_employees[i])
            print("{}. {} {}. - {}: {} руб.".format(i + 1, surname, name[0], post, salary))

def get_posts_statistics(employees: list[dict]) -> list[dict]:
    posts_amounts = {}
    posts_average_salaries = {}

    for employee in employees:
        post = employee[POST]
        salary = float(employee[SALARY])

        if post in posts_average_salaries:
            posts_average_salaries[post] += salary
            posts_amounts[post] += 1 
        else:
            posts_average_salaries[post] = salary
            posts_amounts[post] = 1 

    posts_statistics = []
    for post in posts_average_salaries:
        posts_average_salaries[post] = round(posts_average_salaries[post] / posts_amounts[post], 2)
        posts_statistics.append({
            POST : post,
            AVERAGE_SALARY : posts_average_salaries[post],
            EMPLOYEES_AMOUNT : posts_amounts[post]
        })

    return posts_statistics

def print_posts_statistics(employees: list[dict]):
    posts_statistics = get_posts_statistics(employees)
    print("СТАТИСТИКА ПО ДОЛЖНОСТЯМ")
    print(tabulate(posts_statistics, headers='keys', tablefmt='grid'))

def get_veterans(employees: list[dict]) -> list[dict]:
    veterans = []
    for employee in employees:
        if int(employee[EXPERIENCE]) >= 5:
            veterans.append(employee.copy())

    return veterans

def write_veterans(employees: list[dict], filename):
    veterans = get_veterans(employees)

    with open(file=filename, mode='w', encoding="UTF-8") as file:
        for veteran in veterans:
            surname, name, post, _, experience = split_employee(veteran)
            file.write("{} {}. - {} (Стаж: {} лет)\n".format(surname, name[0], post, experience))

def write_bonus_proposal(employees: list[dict], filename):
    bonus_employees = []

    for employee in employees:
        if 3 <= int(employee[EXPERIENCE]) <= 5:
            bonus_employee = employee.copy()
            bonus_employee[SALARY] = round(float(bonus_employee[SALARY]) * 1.15, 2)
            bonus_employees.append(bonus_employee)

    write_employees(bonus_employees, filename)