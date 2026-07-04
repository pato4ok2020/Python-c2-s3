def sum_digits(num):
    num_buf = num
    sum = 0

    while num_buf != 0:
        sum += num_buf % 10
        num_buf //= 10

    return sum

def product_digits(num):
    num_buf = num
    product = 1
    while num_buf > 0: 
        product *= num_buf % 10
        num_buf //= 10
    
    return product

num = abs(int(input("Введите трехзначное число: ")))

if num < 100 or num > 999:
    print("Число должно быть трехзначным")
else:
    sum = sum_digits(num)
    print("Сумма цифр: {}".format(sum))

    product = product_digits(num)
    print("Произведение цифр: {}".format(product))