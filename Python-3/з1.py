import math

def f(x):
    fraction = (math.log10((x - 27) ** 3)) / (2 * x + 7)
    sqrt = math.sqrt(math.sqrt(x + 5))
    return 0.5 * fraction + sqrt

def validate_x(x):
    if x - 27 <= 0:
        return False
    
    if 2 * x + 7 == 0:
        return False
    
    if x + 5 < 0:
        return False
    
    return True

x = int(input("Введите x: "))

if validate_x(x):
    result = round(f(x), 3)
    print(f"f(x) = {result}")
else:
    print("При данном значении x функция не существует!")