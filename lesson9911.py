expenses = []


def show_expenses() -> None:
    print(expenses)


def add_expense(expenses: list) -> None:
    add = int(input('Введите число:'))
    expenses.append(add)


def get_max_expense(expenses: list) -> None:
    if expenses:
        total = max(expenses)
        print(total)
    else:
        print('Списк пуст')


def get_expenses_above_limit_percent(expenses: list) -> float:
    if not expenses:
        print('Расходов нету')
        return

    limit = float(input("Введите лимит: "))
    count = 0
    for x in expenses:
        if x > limit:
            count += 1

    percent = (count / len(expenses)) * 100
    print(f"Больше лимита: {percent}%")




def main() -> None:
    while True:
        user_run = int(input('Введите число --> 1 показать список, 2 добавить, 3 максимальная потрата, 4 процент'))
        if user_run == 1:
            show_expenses()
        elif user_run == 2:
            add_expense(expenses)
        elif user_run == 3:
            get_max_expense(expenses)
        elif user_run == 4:
            get_expenses_above_limit_percent(expenses)
        elif user_run == 5:
            break
main()
