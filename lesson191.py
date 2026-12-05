<<<<<<< HEAD
# Task 1
# user_word = input("Введите слова:")
# user_number = int(input('Введите число'))

# total = user_word.split()

# result = total[:user_number]

# print(result)

# print(total)

# Task 2

words = input("Введіть слова через пробіл: ")

emails_test = words.split()
emails = []

for i in emails_test:
    total = i[:] + '@gmail.com'
    emails.append(total)


print(emails)
=======
# user_index = int(input('Введите индекс:'))
# user_text = input('Введите рядок:')
#
# if user_index > len(user_text):
#     print(user_text[user_index])
# text = input("Введіть рядок: ")
#
# start = int(input("Введіть початковий індекс: "))
# end = int(input("Введіть кінцевий індекс: "))
#
# segment = text[start: end]
#
# print(segment)
# user_text = input('Введите рядок:')
# user_index = int(input('Введите число:'))
#
# print(user_text[:user_index])
# print(user_text[-user_index:])
# user_text = input('Введите текст:')
#
# if user_text[-1:] in '.!?':
#     print('У вас есть .!?')

# text = input("Введіть рядок: ")
#
# if text[0]:
#     print("Перший символ — велика літера")
# else:
#     print("Перший символ — не велика літера")

# user_text = input('Введите текст:')
#
# if user_text == user_text[::-1]:
#     print('Це полиндром')
# else:
#     print('Це не полиндром')

# user_text = input('Введите текс:')
# user_index = input('Введите индекс:')
#
# print(user_text.index(user_index))

# user_text = input('Введите текс:')
# user_index = input('Введите индекс:')
#
# for i in range(len(user_text)):
#     if user_text[i] == user_index:
#         print(i)

#
# gerund = ""
# past_tense = ""
# vowel_start = ""
# other = ""
#
# while True:
#     user_slova = input('Введите слова:').lower()
#
#     if user_slova.upper() == 'EXIT':
#         break
#     elif user_slova[-3:] == 'ing':
#         gerund += user_slova
#     elif user_slova[-2:] == 'ed':
#         past_tense += user_slova
#     elif user_slova in 'aeuio':
#         vowel_start += user_slova
#     else:
#         other += user_slova
# print(gerund,past_tense,vowel_start,other)
#
>>>>>>> main

