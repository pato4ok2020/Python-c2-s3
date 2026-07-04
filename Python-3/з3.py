character_trait = input("Введите вашу главную черту характера: ")

print("Я невероятно {} и я об этом знаю!".format(character_trait))

print('-' * len(character_trait))

character_trait_upper = character_trait.upper()
print(character_trait_upper)

print("Длина наименования черты характера:", len(character_trait_upper))

if 'С' in character_trait_upper:
    print("Буква 'c' есть в названии")
else:
    print("Буквы 'c' нет в названии")

print("Буква 'a' повторяется: {} раз".format(character_trait_upper.count('А')))