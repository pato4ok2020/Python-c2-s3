LOWER_LETTERS = "qwertyuiopasdfghjklzxcvbnmёйцукенгшщзхъфывапролджэячсмитьбю"
UPPER_LETTERS = LOWER_LETTERS.upper()
DIGITS = "1234567890"
SPECIAL_CHARS = "!@#$"

password = input("Введите пароль: ")

is_more_8_chars = True
has_lower = False
has_upper = False
has_digit = False
has_special = False

if len(password) < 8:
    is_more_8_chars = False

for char in password:
    if not has_lower:
        if char in LOWER_LETTERS:
            has_lower = True

    if not has_upper:
        if char in UPPER_LETTERS:
            has_upper = True

    if not has_digit:
        if char in DIGITS:
            has_digit = True

    if not has_special:
        if char in SPECIAL_CHARS:
            has_special = True

    if is_more_8_chars and has_upper and has_lower and has_digit and has_special:
        break

is_valid = is_more_8_chars and has_upper and has_lower and has_digit and has_special

if not is_valid:
    print("Пароль неверный!")

    if not is_more_8_chars:
        print("Длина должна быть не менее 8 символов.")
    if not has_upper:
        print("Пароль должен содержать хотя бы одну заглавную букву.")
    if not has_lower:
        print("Пароль должен содержать хотя бы одну строчную букву.")
    if not has_digit:
        print("Пароль должен содержать хотя бы одну цифру.")
    if not has_special:
        print("Пароль должен содержать хотя бы один специальный символ (например, !, @, #, $).")
else:
    print("Пароль верный!")