import random


drawing = [
    '0', '0', '0',
    '0', '0', '0',
    '0', '0', '0'
]

def computer_move():
    while True:
        stroke_computer = random.randint(0,8)
        for i in range(0,9,3):
            print(drawing[i],drawing[i+1],drawing[i+2])
            if drawing[stroke_computer] == '0':
                drawing[stroke_computer] = '+'
                break


def user_move() -> None:
    while True:
        stroke = int(input('999 -> Выход ; Введите ход:'))
        if stroke == 999:
            print('Вы закончили играть!')
            return
        if drawing[stroke] == '0':
            drawing[stroke] = 'x'
        for i in range(0,9,3):
            print(drawing[i],drawing[i+1],drawing[i+2])
            if drawing[stroke] == '0':
                drawing[stroke] = 'x'
                break



def main():
    while True:
        user_move()
        computer_move()
main()
