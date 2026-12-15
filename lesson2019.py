# Task 1
# def describe_product(name, price, currency="грн", available=True):
#     print(f"Товар: {name}")
#     print(f"Ціна: {price} {currency}")

#     if available:
#         print("Наявність: є в наявності")
#     else:
#         print("Наявність: немає в наявності")


# describe_product('ноутбук',25000,)
# describe_product('Лампа',21.50,currency='usd',available=False)

# Task 2

# def order_drink(name, size, milk="без молока", sugar=0, takeaway=False):
#     if takeaway:
#         print(f'Ваш напиток: {name}\nРазмез: {size}\nМолоко/Цукор:{milk},{sugar}\nНапиток с собой')
#     else:
#         print(f'Ваш напиток: {name}\nРазмез: {size}\nМолоко/Цукор:{milk},{sugar}\nНапиток здесь')

# order_drink('Лате','Средний розмер',milk='Вивсяне молоко',sugar=2,)

# Task 3


# def things(day,month:str,essential_items=['паспорт', 'зарядка', 'гроші'],extra=[]) -> None:
#     if month in('Декабрь','Январь','Февраль'):
#         essential_items.extend(['Шапка','Перчатки'])

#     elif month in('Июнь','Июль','Август'):
#         essential_items.extend(['Крем','Очки'])

#     elif month in ('сентябрь','ноябрь','октябрь'):
#         essential_items.append('Дощовик')

#     if day > 7:
#         if 'Одежда ' not in essential_items:
#             essential_items.append('Одежда')
#             extra.append('Дополнитильная одежда')
#     for i in extra:
#         if i not in essential_items:
#             essential_items.append(i)

#     return essential_items
# print(things(8,'Декабрь'))
# 
def things(day,month:str,essential_items=['паспорт', 'зарядка', 'гроші'],extra=[]) -> None:
    if month in('Декабрь','Январь','Февраль'):
        essential_items.extend(['Шапка','Перчатки'])

    elif month in('Июнь','Июль','Август'):
        essential_items.extend(['Крем','Очки'])

    elif month in ('сентябрь','ноябрь','октябрь'):
        essential_items.append('Дощовик')

    if day > 7:
            if 'Одежда ' not in essential_items:
                essential_items.append('Одежда')
                extra.append('Дополнитильная одежда')

    return essential_items
print(things(8,'Декабрь'))
