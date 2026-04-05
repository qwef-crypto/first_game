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
        random_answer = random.randint(1, 10)
        if random_answer >= 1 and random_answer <= 7:
            sort_rating[i] += 1
            print(f'игрок номер {i} угадал!')
        else:
            print('Вы не угадали')
            print(f'правльный ответ: {num}')
    print('баллы игроков', sort_rating)
    print('Пользователь, хочешь ли ты отдать кому-нибудь балл?')
    unswer = input('введите ответ')
    if unswer == 'да':
        name = input('введи имя этого игрока')
        sort_rating[name] += 1
    min_value = min(sort_rating.values())
    min_keys = [i for i, k in sort_rating.items() if k == min_value]
    if len(min_keys) > 1:
        loser = input('у некоторых игроков одинаковое количество минимальных баллов, введи имя того, кого хочешь выкинуть из игры:')
        del sort_rating[loser]
    else:
        del sort_rating[min_keys[0]]
    print(sort_rating)



