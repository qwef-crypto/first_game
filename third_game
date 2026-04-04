import random
import time
def third_game(sort_rating):
    print('Начинается третья игра')
    print('правила игры:')
    print('На экране появится 5-значное число, игрокам надо запомнить это число за 5 секунд ')
    for i in sort_rating.keys():
        print('Игрок:', i)
        num = random.randint(10000, 99999)
        print(f'Запомните число: {num}')
        time.sleep(5)
        print('Время вышло')
        answer = int(input('Введите число'))
        if answer == num:
            sort_rating[i] += 1
            print(f'игрок номер {i} угадал!')
        else:
            print('Вы не угадали')
            print('правльный ответ: {num}')


