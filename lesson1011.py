
# def print_text():
#     print("""Don't compare yourself with anyone in this world…
# if you do so, you are insulting yourself.""")
# print_text()

# def draw_square(side: int, symbol: str, is_full: bool = True):
#     borad = []
#     for i in range(side):
#         borad.append([symbol] * side)
#
#     if not is_full:
#         for i in range(1, side - 1):
#             for j in range(1, side - 1):
#                 borad[i][j] = " "
#     for row in borad:
#         print(i)
# draw_square(5,'#',False)

def order_coffee():
    while True:
        print('1. показати меню 2. замовити каву 3. вихід')
        number = int(input('Введите число:'))
        if number == 1:
            show_menu()
        if number == 2:
            coffee_name = input('Введите назвнаие кофе:')
            quantity = int(input('Введите количество'))
            total_pice = get_coffee_price(quantity,coffee_name)
            print(f'Цена вышего заказа: {total_pice}')
        if number == 3:
            break
def show_menu():
    print("У кав’ярні подають такі напої:")
    print("● Еспресо – 60 грн")
    print("● Американо – 75 грн")
    print("● Капучино – 90 грн")
    print("● Латте – 100 грн")


def get_coffee_price(cups_count: int, name_cups: str) -> int:
    if name_cups == 'Еспресо':
        return cups_count * 60
    if name_cups == 'Американо':
        return cups_count * 75
    if name_cups == 'Капучино':
        return cups_count * 90
    if name_cups == 'Латте':
        return cups_count * 100


def main():
    order_coffee()
main()
