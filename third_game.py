import random
import time
import funkshens
import os
def third_game(sort_rating):
    print('Начинается третья игра')
    time.sleep(2)
    print('правила игры:')
    time.sleep(1)
    print('На экране появится 5-значное число, игрокам надо запомнить это число за 5 секунд ')
    time.sleep(3)
    for i in sort_rating.keys():
        print('Игрок:', i)
        time.sleep(3)
        num = random.randint(10000, 99999)
        print(f'Запомните число: {num}')
        print('Время пошло')
        time.sleep(2)
        for j in range(5):
            print(j)
            time.sleep(1)
        os.system("cls")
        print('Время вышло')
        random_answer = random.randint(1, 10)
        if random_answer >= 1 and random_answer <= 7:
            sort_rating[i] += 1
            print(f'игрок {i} угадал!')
            time.sleep(2)
        else:
            print('Игрок не угадал')
            time.sleep(1)
            print(f'правльный ответ: {num}')
    funkshens.itogi(sort_rating)



