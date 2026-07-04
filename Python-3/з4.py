list = [234.345, 542, "yes", None, 34, True, "no", 223, 403, False]
new_list = []

for el in list:
    if isinstance(el, int) and not isinstance(el, bool):
        if el % 2 == 0:
            new_list.append(el)

print(new_list) 