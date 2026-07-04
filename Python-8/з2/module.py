from constants import *

def is_word_start(word, seq):
    for letter in word:
        if letter.lower() in ALPHABET:
            return letter.lower() in seq
        elif not letter.lower() in OTHER_VALID_CHARS:
            break
    
    return False