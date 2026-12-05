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

