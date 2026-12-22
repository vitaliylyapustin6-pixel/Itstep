# Taskk 1
def describe_product(name, price, currency="грн", available=True):
    print(f"Товар: {name}")
    print(f"Ціна: {price} {currency}")

    if available:
        print("Наявність: є в наявності")
    else:
        print("Наявність: немає в наявності")


# позиційні параметри
describe_product('ноутбук', 25000, "грн", True)

# іменні
describe_product(price=25000, currency="грн", available=True, name='ноутбук')

# Task 2

# def order_drink(name, size, milk="без молока", sugar=0, takeaway=False):
#     print(f'Ваш напиток: {name}\nРазмез: {size}\nМолоко/Цукор:{milk},{sugar}')
#     if takeaway and sugar > 0:
#         print('Напиток с собой')
#     else:
#         print('Напиток здесь')
#         print('Без цукру')

# order_drink('Лате','Средний розмер',milk='Вивсяне молоко',sugar=2,)

# Task 3

# def pack_items(day,month:str,essential_items=['паспорт', 'зарядка', 'гроші'],extra=[]) -> None:
#     if essential_items is None:
#         essential_items = ['паспорт', 'зарядка', 'гроші']
    
#     if month in('Декабрь','Январь','Февраль'):
#         essential_items.extend(['Шапка','Перчатки'])

#     elif month in('Июнь','Июль','Август'):
#         essential_items.extend(['Крем','Очки'])

#     elif month in ('сентябрь','ноябрь','октябрь'):
#         essential_items.append('Дощовик')

#     if day > 7:
#             if 'Одежда ' not in essential_items:
#                 essential_items.append('Одежда')
#                 extra.append('Дополнитильная одежда')
#     if extra is None:
#         extra = []

#     return essential_items
# print(pack_items(8,'сентябрь'))
