s = input("Введите строку s: ")
s0 = input("Введите строку s0: ")

if s0 == "":
    print("s0 не может быть пустой!")
else:
    new_s = []

    i = 0
    while i < len(s):
        end = i + len(s0)
        if end <= len(s):
            piece = s[i:end]
            if piece == s0:
                i += len(s0)
            else:
                new_s.append(s[i])
                i += 1
        else:
            new_s.append(s[i:])
            break

    print("".join(new_s))