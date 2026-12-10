# def show_list(items):
#     if not items:
#         print('Список пустой')
#     for item in items:
#         print(f"    {item}")

# products = ["Хлеб", "Молоко", "Сыр", "Яблоки"]
# show_list(products)

# def find_names(names: list, letter: str) -> list[str]:
#     correct_names = []

#     for name in names:
#         if name[0] == letter:
#             correct_names.append(name)

#     return correct_names


# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names(names,'А')

# print(filtered_names)

# def pop(items: list):
#     items.pop(0)


# number = [1,4,5,22,5]
# pop(number)
# print(number)

def playlist(items: list):
    while True:
        user_musiс = int(input('''Введите: 1 => Показать весь плейлист,2 => Добавить песню на конец списка,
        3 => Удалить песню за названием,4 => Найти песню по пол частыни название,5 => Перемишат плейлист,6 => Выход из програмы '''))

        if user_musiс == 1:
            print(items)
        elif user_musiс == 2:
            song = input('Введите название песни')
            items.append(song)
            print('Пясня добавлена в конец списка')
        elif user_musiс == 3:
            song_delite = input('Введите название песни которое хотите удалить')
            for i in items:
                if i in song_delite:
                    spisok.remove(song_delite)
                else:
                    print('Песни не оказалось)')
        elif user_musiс == 4:
            grep = input('Введите название песни')
            for i in items:
                if grep in i:
                    print('Мы нашли песни:',i)
                else:
                    print('Нет такого название')
        elif user_musiс == 6:
            print('Вы вышли из приложения')
            break
        
        
        else:
            print('Такого тут нету')

spisok = ['hot']
playlist(spisok)
print(spisok)