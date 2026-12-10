# task 1
# def text():
#     print("""Don't let the noise of others' opinions
#     drown out your own inner voice.""")

# for i in range(1,3+1):
#     text()

# task 2
# def calculate_delivery(order_price):
#     if order_price >= 1000:
#         result = 0
#     else:
#         result = 80
#     return result

# delivery = calculate_delivery(1500)
# print('Доставка стоит вам:',delivery)

# task 3

# def get_positive_number(prompt):
#     while True:
#         if age < 0:
#             print('Продолжаем')
#         else:
#             return age
        



# age = int(input("Введіть ваш вік: "))
# print("Ваш вік:", age)

# taks 4


# def calculate_delivery(order_price):
#     if order_price >= 1000:
#         result = 0
#     else:
#         result = 80
#     return result


# def get_positive_number(prompt):
#     while True:
#         num = float(input(prompt))
#         if num < 0:
#             print('Можете ввести не - число')
#         else:
#             return num

# def order(a,b):
#     return a + b


# order_1 = get_positive_number('Введите Стоимость')
# delivery = calculate_delivery(order_1)
# total = order(order_1,delivery)
# print(total)
# print(delivery)

# task 5

def line(a,b,c):
    if c:
        return a * b
    else:
        for i in range(a):
            print(b)

abc = line(5,'*',False)