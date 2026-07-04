def sum_even(num: int):
    digits = str(num)
    sum = 0

    for digit in digits:
        int_digit = int(digit)
        if int_digit % 2 == 0:
            sum += int_digit
    
    return sum
    
filename = "data.txt"

with open(file=filename, mode='w') as file:
    for i in range(1, 10001):
        file.write("{} : {}\n".format(i, sum_even(i)))