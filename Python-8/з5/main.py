from employee_processor import *
from tabulate import tabulate

employees_file = r"з5\employees.csv"
veterans_file = r"з5\veterans.txt"
bonus_proposal_file = r"з5\bonus_proposal.csv"

employees = read_employees(employees_file)

print("ВСЕ СОТРУДНИКИ")
print_employees(employees)

print_sort_by_salary_employees(employees)
print_top_employees(employees)
print_posts_statistics(employees)
write_veterans(employees, veterans_file)
write_bonus_proposal(employees, bonus_proposal_file)