from constants import *
from module import is_word_start
from pathlib import Path
import colorama

colorama.init(autoreset=True)

filename = Path(__file__).parent / r'poem.txt'

try:
    vowel_amount = 0
    consonant_amount = 0

    with open(file=filename, mode='r', encoding="UTF-8") as file:
        print("---------------------")
        for line in file:
            words = line.split()
            colored_words = []
            for word in words:
                if is_word_start(word, VOWELS):
                    vowel_amount += 1
                    colored_words.append(colorama.Back.BLUE + word + colorama.Style.RESET_ALL)
                elif is_word_start(word, CONSONANT):
                    consonant_amount += 1
                    colored_words.append(colorama.Back.GREEN + word + colorama.Style.RESET_ALL)
                else:
                    colored_words.append(word)

            print(" ".join(colored_words))
        print("\n---------------------")
    
    print("Кол-во согласных:", consonant_amount)
    print("Кол-во гласных:", vowel_amount)

    if vowel_amount > consonant_amount:
        print("Начинающихся на гласные больше!")
    elif vowel_amount == consonant_amount != 0:
        print("Начинающихся на гласные и согласные поровну!")
    elif vowel_amount < consonant_amount:
        print("Начинающихся на согласные больше!")
    else:
        print("В тексте отсутствую слова начинающиеся на гласные или согласные буквы!")

except Exception as ex:
    print("Стих введен неверно!")