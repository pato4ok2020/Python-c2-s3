N = int(input("Введите N: "))

if N <= 0:
    print("N должно быть > 0")
else:
    for num in range(1, N + 1):
        amount_dividers = 1
        if num != 1:
            amount_dividers += 1
        
        for divider in range(2, num // 2 + 1):
            if num % divider == 0:
                amount_dividers += 1

        print(num, end=" ")
        for i in range(amount_dividers):
            print('*', end="")
        print()