"""
Домашнее задание за 03.12.2026 
"""

import random

# список з варіантами слів
words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

# вибіп випадково слова зі списку
secret_word = random.choice(words)

while True:
    print('Слово состоит из 5 букв попытайтесь его отгадать')
    word = input('слово:')

    if secret_word == word:
        print('Вы угадали слово целиком')
        break

    index = 0
    for letter in word:
        if letter == secret_word[index]:
            print(letter, '- на своём месте')
        elif letter in secret_word:
            print(letter, '- есть в слове, но не там')
        else:
            print(letter, '- такой буквы нет')
        index += 1
    
    if word == 'END':
        break