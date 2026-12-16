# def first_name(name: str) -> None:
#     print('«You are welcome,{name}')
#
# first_name('Vitalii')

# Task 2
# def total(a: int,b: int,operation='add'):
#     if operation == 'add':
#         print(a+b)
#     elif operation == 'diff':
#         print(a-b)
#     elif operation == 'mult':
#         print(a*b)
#     else:
#         print('Found')
#
# total(4,6)

def snake_case(holiday_name,guests=0):
    if guests > 0:
        for i in range(1,guests+1):
            print(f'{i}, you are invited to {holiday_name}')
    else:
        print('No guests')

snake_case('Новый год',2)
