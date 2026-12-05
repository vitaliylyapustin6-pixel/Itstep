# Task 1
# user_word = list(input('Введите слово:'))
# index = int(input('Введите индекс:'))

# user_word[index] = '*'

# total = ''.join(user_word)

# print(total)

# Task 2

# word = input("Введіть слово: ")

# result = word[0].upper() + word[1:-1] + word[-1].upper()

# print(result)

# Task 3

result = []

while True:
    user_word = input('Введите слова:')

    if user_word == 'END':
        break

    if user_word[0] == user_word[-1:]:
        print('Поехали дальше)!')
        result.append(user_word)

    else: print('Продолжаем)!')

print(result)